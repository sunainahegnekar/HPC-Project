def gpu_frequency_count(text):
    try:
        import numpy as np
        from numba import cuda

        text_array = np.array([ord(c) for c in text], dtype=np.int32)
        freq_array = np.zeros(256, dtype=np.int32)

        d_text = cuda.to_device(text_array)
        d_freq = cuda.to_device(freq_array)

        threads_per_block = 256
        blocks = (len(text_array) + threads_per_block - 1) // threads_per_block

        frequency_kernel[blocks, threads_per_block](d_text, d_freq)

        return d_freq.copy_to_host()

    except:
        # fallback if GPU not available
        from collections import Counter
        print("GPU not available, using CPU fallback")
        return Counter(text)