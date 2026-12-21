#!/usr/bin/env python3
# /// script
# dependencies = []
# ///
"""
Estimate training time and cost for TRL jobs.

Usage:
    python estimate_cost.py --model <model> --dataset <dataset> --hardware <flavor>
    
Example:
    python estimate_cost.py --model Qwen/Qwen2.5-0.5B --dataset trl-lib/Capybara --hardware a10g-large
"""

import argparse
import re
import sys

# Hardware costs per hour (approximate)
HARDWARE_COSTS = {
    "t4-small": 0.75,
    "t4-medium": 1.50,
    "l4x1": 2.50,
    "a10g-small": 3.50,
    "a10g-large": 5.00,
    "a10g-largex2": 10.00,
    "a10g-largex4": 20.00,
    "a100-large": 10.00,
}

# Match standalone size tokens such as "0.5B", "7b", or "13b" without
# matching substrings like "3B" inside "13B" or "7B" inside "8x7B".
MODEL_SIZE_RE = re.compile(r"(?<![A-Za-z0-9.])(\d+(?:\.\d+)?)[bB](?![A-Za-z0-9])")
# Match underscore-decimal size tokens such as "Qwen-1_8B" or "stablelm-2-1_6b"
# (not preceded by an underscore, to avoid version tokens like "llama_2_7b").
UNDERSCORE_DECIMAL_RE = re.compile(
    r"(?<![A-Za-z0-9._])(\d+_\d+)[bB](?![A-Za-z0-9])"
)
# Match ambiguous digit-underscore-digit-B forms (e.g., "llama_2_7b") so they
# fail safe to None rather than returning the suffix ("7.0").
AMBIGUOUS_UNDERSCORE_SIZE_RE = re.compile(r"(?<=\w)_\d+_\d+[bB](?![A-Za-z0-9])")
# Match MoE markers such as active-parameter tokens ("A3B", "A22B") or expert
# counts ("16E", "128E") as well as multiplier notation ("8x7B").
MOE_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9])(?:\d+x\d+(?:\.\d+)?[bB]|[aA]\d+(?:\.\d+)?[bB]|\d+[eE])(?![A-Za-z0-9])"
)

def estimate_training_time(model_params, dataset_size, epochs, hardware):
    """Estimate training time in hours."""
    # Rough estimates based on empirical observations
    # These are approximations and actual times will vary
    
    base_time_per_1k_examples = 0.1  # hours for 1B model on a10g-large
    
    # Adjust for model size
    time = base_time_per_1k_examples * model_params * (dataset_size / 1000) * epochs
    
    # Adjust for hardware (relative to a10g-large baseline)
    hardware_multipliers = {
        "t4-small": 2.0,
        "t4-medium": 1.5,
        "l4x1": 1.2,
        "a10g-small": 1.3,
        "a10g-large": 1.0,
        "a10g-largex2": 0.6,
        "a10g-largex4": 0.4,
        "a100-large": 0.7,
    }
    
    multiplier = hardware_multipliers.get(hardware, 1.0)
    time *= multiplier
    
    return time

def parse_args():
    parser = argparse.ArgumentParser(description="Estimate training cost for TRL jobs")
    parser.add_argument("--model", required=True, help="Model name or size (e.g., 'Qwen/Qwen2.5-0.5B' or '0.5B')")
    parser.add_argument("--dataset", required=True, help="Dataset name")
    parser.add_argument("--hardware", required=True, choices=HARDWARE_COSTS.keys(), help="Hardware flavor")
    parser.add_argument("--dataset-size", type=int, help="Override dataset size (number of examples)")
    parser.add_argument("--epochs", type=int, default=3, help="Number of training epochs")
    return parser.parse_args()

def extract_model_size(model_name):
    """Extract model size in billions of parameters, or return None if unrecognized."""
    # Ignore the Hub owner prefix (e.g., "7B-lab/Qwen2.5-0.5B" -> "Qwen2.5-0.5B").
    repo_name = model_name.rsplit("/", 1)[-1]
    if not MOE_TOKEN_RE.search(repo_name) and not AMBIGUOUS_UNDERSCORE_SIZE_RE.search(
        repo_name
    ):
        underscore_match = UNDERSCORE_DECIMAL_RE.search(repo_name)
        if underscore_match:
            return float(underscore_match.group(1).replace("_", "."))
        match = MODEL_SIZE_RE.search(repo_name)
        if match:
            return float(match.group(1))

    print(
        f"⚠️  Warning: could not determine model size from '{model_name}'; "
        "automated cost and duration estimate unavailable.",
        file=sys.stderr,
    )
    return None

def main():
    args = parse_args()
    
    # Extract model parameters
    model_params = extract_model_size(args.model)
    if model_params is None:
        print(f"📊 Model: {args.model} (unknown size)")
        print("Automated cost and duration estimate is unavailable for this model.")
        print("Verify model size and current Hugging Face Jobs pricing before approving GPU spend.")
        return

    print(f"📊 Model: {args.model} (~{model_params}B parameters)")
    
    # Estimate dataset size (would need to load to get real size)
    if args.dataset_size:
        dataset_size = args.dataset_size
    else:
        # Common dataset sizes (approximations)
        dataset_sizes = {
            "trl-lib/Capybara": 16000,
            "Anthropic/hh-rlhf": 160000,
        }
        dataset_size = dataset_sizes.get(args.dataset)
        if dataset_size is None:
            dataset_size = 10000
            print(
                f"⚠️  Warning: dataset size for '{args.dataset}' is unknown; "
                "defaulting to 10000 examples. Pass --dataset-size before approving GPU spend.",
                file=sys.stderr,
            )
    
    print(f"📦 Dataset: {args.dataset} (~{dataset_size} examples)")
    print(f"🔄 Epochs: {args.epochs}")
    print(f"💻 Hardware: {args.hardware}")
    print()
    
    # Estimate training time
    estimated_hours = estimate_training_time(model_params, dataset_size, args.epochs, args.hardware)
    estimated_cost = estimated_hours * HARDWARE_COSTS[args.hardware]
    
    # Recommend timeout with buffer
    recommended_timeout_hours = estimated_hours * 1.3  # 30% buffer
    
    print(f"⏱️  Estimated training time: {estimated_hours:.1f} hours")
    print(f"💰 Estimated cost: ${estimated_cost:.2f}")
    print(f"⏰ Recommended timeout: {recommended_timeout_hours:.1f}h (with 30% buffer)")
    print()
    
    # Warnings and recommendations
    if estimated_hours > 4:
        print("⚠️  Long training time - consider:")
        print("   - Using faster hardware")
        print("   - Reducing epochs")
        print("   - Using a smaller dataset subset for testing")
    
    if model_params >= 7 and args.hardware not in ["a10g-largex2", "a10g-largex4", "a100-large"]:
        print("⚠️  Large model - consider using:")
        print("   - Larger GPU (a100-large)")
        print("   - Multi-GPU setup (a10g-largex2 or a10g-largex4)")
        print("   - LoRA/PEFT for memory efficiency")
    
    print()
    print("📋 Example job configuration:")
    print(f"""
hf_jobs("uv", {{
    "script": "your_training_script.py",
    "flavor": "{args.hardware}",
    "timeout": "{recommended_timeout_hours:.0f}h",
    "secrets": {{"HF_TOKEN": "$HF_TOKEN"}}
}})
""")

if __name__ == "__main__":
    main()
