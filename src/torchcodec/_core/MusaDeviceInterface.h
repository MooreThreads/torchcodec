#pragma once

#include "src/torchcodec/_core/DeviceInterface.h"
#include "src/torchcodec/_core/CpuDeviceInterface.h"
#include "src/torchcodec/_core/FFMPEGCommon.h"

namespace facebook::torchcodec {

class MusaDeviceInterface : public DeviceInterface {
 public:
  MusaDeviceInterface(const torch::Device& device);

  virtual ~MusaDeviceInterface();

  std::optional<const AVCodec*> findCodec(const AVCodecID& codecId) override;

  void initializeContext(AVCodecContext* codecContext) override;

  void convertAVFrameToFrameOutput(
      const VideoStreamOptions& videoStreamOptions,
      const AVRational& timeBase,
      UniqueAVFrame& avFrame,
      FrameOutput& frameOutput,
      std::optional<torch::Tensor> preAllocatedOutputTensor =
          std::nullopt) override;

 private:
  AVBufferRef* ctx_ = nullptr;
  std::unique_ptr<CpuDeviceInterface> cpuDeviceInterface_{};

  // Cache for NV12 to YUV420P conversion
  UniqueSwsContext nv12ToYuv420pContext_;
  int cachedWidth_ = 0;
  int cachedHeight_ = 0;
};

} // namespace facebook::torchcodec
