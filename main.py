from src.huffman_cpu import build_tree, generate_codes, encode
from src.huffman_gpu import gpu_frequency_count
from src.utils import measure_time

# Read input
with open("data/sample_text.txt", "r") as f:
    text = f.read()

# CPU Execution
tree, cpu_time = measure_time(build_tree, text)
codes = generate_codes(tree)
encoded_text = encode(text, codes)

print("CPU Encoding Done")
print("CPU Time:", cpu_time)

# GPU Execution (frequency only)
gpu_freq, gpu_time = measure_time(gpu_frequency_count, text)

print("GPU Frequency Calculation Done")
print("GPU Time:", gpu_time)