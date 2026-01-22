# torchcodec_musa

摩尔线程致力于构建完善好用的国产GPU应用生态，自主研发了MUSA架构及软件平台。torchcodec项目针对音视频编解码提供快速，高效，便捷的实现，支持CPU及NVIDIA GPU的CUDA加速能力。为了方便摩尔线程GPU用户使用torchcodec，我们发起torchcodec-musa开源项目，为torchcodec提供MUSA加速，让用户可释放摩尔线程GPU的澎湃算力。

现在的torchcodec不支持摩尔线程GPU，因此我们新增了MUSA设备后端。torchcodec-musa接口与官方接口一致，用户只需配置`device="musa"`参数既可使用摩尔线程GPU的编解码加速，开箱即用。

## 依赖

- musa_toolkit >= 4.3.4
- [torch_musa](https://github.com/MooreThreads/torch_musa) >= v2.7.0
- [FFmpeg](https://github.com/MooreThreads/FFmpeg)
- mt-container-toolkit >= 2.1.1-1
- pytorch >= v2.7.0

## Docker Image
推荐使用摩尔线程官方docker镜像，拉取命令如下：
```bash
docker run -d --env MTHREADS_VISIBLE_DEVICES=all \
--env MTHREADS_DRIVER_CAPABILITIES=all \
--name torchcodec registry.mthreads.com/presale/aivideo/musa-torchcodec-release-public:rc4.3.4-v0.5-qy2-20251229 \
sleep infinity
```

## 使用
### 运行测试
```bash
cd /home/torchcodec
python examples/decoding/basic_musa_example.py
```

## 源码编译
```bash
apt-get install -y vainfo ffmpeg libx264-dev libdav1d-dev libmp3lame-dev nasm yasm libssl-dev sox libsox-fmt-all libsndfile1 libsox-dev pybind11-dev
pip install sox soundfile numpy==1.26.4 matplotlib pandas decord av requests IPython joblib memory_profiler aiohttp pytest
cd FFmpeg
make build && cd build
../configure --enable-shared --enable-libmp3lame --enable-libdav1d --enable-openssl --enable-libx264 --enable-gpl --enable-nonfree
make -j$(nproc) && make install
# and
cd torchcodec
TORCH_DEVICE_BACKEND_AUTOLOAD=0 I_CONFIRM_THIS_IS_NOT_A_LICENSE_VIOLATION=1 ENABLE_MUSA=1 python setup.py bdist_wheel
```

**备注:**
- 摩尔线程云原生部署，请参考[mt-container-toolkit](https://docs.mthreads.com/cloud-native/cloud-native-doc-online/install_guide/)
- 摩尔线程云原生套件[下载路径](https://developer.mthreads.com/sdk/download/CloudNative?equipment=&os=&driverVersion=&version=)
- 如果使用摩尔线程Docker镜像，且mt-container-toolkit版本小于2.1.1-1，参考[更新配置文件](https://docs.mthreads.com/cloud-native/cloud-native-doc-online/install_guide/#:~:text=%23%20mthreads%2Dgmi-,%E6%9B%B4%E6%96%B0%E9%85%8D%E7%BD%AE%E6%96%87%E4%BB%B6,-%EF%BC%88%E4%BD%BF%E7%94%A8%20MUSA%20SDK)，添加如下到driver_caps_config.yaml配置中。

| `组件`       | `路径`            | `标签`              |
| ------------------ | ------------------ | ------------------- |
| `mtgpu_drv_video_1.so`    | `/usr/lib/{{.Machine}}-linux-gnu/dri` | `misc/video`   |
| `mtgpu_drv_video_2.so`    | `/usr/lib/{{.Machine}}-linux-gnu/dri` | `misc/video`   |
| `libvideo`    | `/usr/lib/{{.Machine}}-linux-gnu/` | `libraries/video`   |


## 贡献

欢迎广大用户及开发者使用、反馈，助力torhcodec-musa的功能及性能持续完善。

社区共建，期待广大开发者与我们一道，共同打造MUSA软件生态。我们将陆续推出一系列开源软件MUSA加速项目。
