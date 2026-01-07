import torch
import torch_musa

print(f"{torch.__version__=}")
print(f"{torch.musa.is_available()=}")
print(f"{torch.musa.device_count()=}")
print(f"{torch.musa.get_device_properties(0)=}")


# %%
# Downloading the video
# -------------------------------------
#
# We will use the following video which has the following properties:
#
# - Codec: H.264
# - Resolution: 960x540
# - FPS: 29.97
# - Pixel format: YUV420P
#
# .. raw:: html
#
#    <video style="max-width: 100%" controls>
#      <source src="https://download.pytorch.org/torchaudio/tutorial-assets/stream-api/NASAs_Most_Scientifically_Complex_Space_Observatory_Requires_Precision-MP4_small.mp4" type="video/mp4">
#    </video>
import urllib.request

video_file = "video.mp4"
urllib.request.urlretrieve(
    "https://download.pytorch.org/torchaudio/tutorial-assets/stream-api/NASAs_Most_Scientifically_Complex_Space_Observatory_Requires_Precision-MP4_small.mp4",
    video_file,
)


# %%
# MUSA Decoding using VideoDecoder
# -------------------------------------
#
# To use MUSA decoder, you need to pass in a musa device to the decoder.
#
from torchcodec.decoders import VideoDecoder

decoder = VideoDecoder(video_file, device="musa")
frame = decoder[0]

# %%
#
# The video frames are decoded and returned as tensor of NCHW format.

print(frame.shape, frame.dtype)

# %%
#
# The video frames are left on the GPU memory.

print(frame.data.device)


# %%
# Visualizing Frames
# -------------------------------------
#
# Let's look at the frames decoded by MUSA decoder and compare them
# against equivalent results from the CPU decoders.
timestamps = [12, 19, 45, 131, 180]
cpu_decoder = VideoDecoder(video_file, device="cpu")
musa_decoder = VideoDecoder(video_file, device="musa")
cpu_frames = cpu_decoder.get_frames_played_at(timestamps).data
musa_frames = musa_decoder.get_frames_played_at(timestamps).data


def plot_cpu_and_musa_frames(cpu_frames: torch.Tensor, musa_frames: torch.Tensor):
    try:
        import matplotlib.pyplot as plt
        from torchvision.transforms.v2.functional import to_pil_image
    except ImportError:
        print("Cannot plot, please run `pip install torchvision matplotlib`")
        return
    n_rows = len(timestamps)
    fig, axes = plt.subplots(n_rows, 2, figsize=[12.8, 16.0])
    for i in range(n_rows):
        axes[i][0].imshow(to_pil_image(cpu_frames[i].to("cpu")))
        axes[i][1].imshow(to_pil_image(musa_frames[i].to("cpu")))

    axes[0][0].set_title("CPU decoder", fontsize=24)
    axes[0][1].set_title("MUSA decoder", fontsize=24)
    plt.setp(axes, xticks=[], yticks=[])
    plt.tight_layout()


plot_cpu_and_musa_frames(cpu_frames, musa_frames)


def save_frames_as_images(cpu_frames: torch.Tensor, musa_frames: torch.Tensor, base_filename: str = "frame"):
    """
    Save CPU and MUSA frames as image files.

    Args:
        cpu_frames: Tensor of frames decoded on CPU
        musa_frames: Tensor of frames decoded on MUSA
        base_filename: Base filename for saved images
    """
    try:
        from torchvision.transforms.v2.functional import to_pil_image
        import os
    except ImportError:
        print("Cannot save frames, please run `pip install torchvision`")
        return

    # Create directories for saving images
    cpu_dir = "cpu_frames"
    musa_dir = "musa_frames"
    os.makedirs(cpu_dir, exist_ok=True)
    os.makedirs(musa_dir, exist_ok=True)

    n_frames = len(timestamps)
    for i in range(n_frames):
        # Save CPU frame
        cpu_image = to_pil_image(cpu_frames[i].to("cpu"))
        cpu_filename = os.path.join(cpu_dir, f"{base_filename}_{i}_cpu.bmp")
        cpu_image.save(cpu_filename)
        #print(f"Saved CPU frame to {cpu_filename}")

        # Save MUSA frame
        musa_image = to_pil_image(musa_frames[i].to("cpu"))
        musa_filename = os.path.join(musa_dir, f"{base_filename}_{i}_musa.bmp")
        musa_image.save(musa_filename)
        #print(f"Saved MUSA frame to {musa_filename}")

# %%
# Save frames as images
# -------------------------------------
#
# Save the decoded frames to image files for further inspection.
#save_frames_as_images(cpu_frames, musa_frames, "decoded_frame")


# %%
#
# They look visually similar to the human eye but there may be subtle
# differences because MUSA math is not bit-exact with respect to CPU math.
#
frames_equal = torch.equal(cpu_frames.to("musa"), musa_frames)
mean_abs_diff = torch.mean(
    torch.abs(cpu_frames.float().to("musa") - musa_frames.float())
)
max_abs_diff = torch.max(torch.abs(cpu_frames.to("musa").float() - musa_frames.float()))
print(f"{frames_equal=}")
print(f"{mean_abs_diff=}")
print(f"{max_abs_diff=}")
