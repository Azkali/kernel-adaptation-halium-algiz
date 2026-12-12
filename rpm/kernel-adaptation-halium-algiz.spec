# Device details
%define device halium-algiz

# Kernel target architecture
%define kernel_arch arm64

# clang 15 flags narrowing printf formats (%hx for u32) that clang 18 accepts
%define kcflags "KCFLAGS=-Wno-error=format"

# Compiler to use. SailfishOS has no lld, so link with GNU ld
%define makeopts LLVM=1 LLVM_IAS=1 LD=ld.bfd HOSTLD=ld.bfd
%define clangtriple aarch64-linux-gnu-
%define crosscompile aarch64-linux-gnu-
%define crosscompile32 arm-linux-androideabi-

# RPM target architecture, remove to leave it unaffected
# You should have a good reason to change the target architecture
# (like building on aarch64 targeting an armv7hl repository)
%define device_target_cpu aarch64

# GKI android15-6.6 with the mt6877 config from the device module tree,
# merged the same way as the UBports port, then our SailfishOS options
%define defconfig gki_defconfig
%define kernel_config_fragments kernel_device_modules-6.6/arch/arm64/configs/mgk_64_k66_defconfig kernel_device_modules-6.6/kernel/configs/mt6877_overlay.config kernel_device_modules-6.6/kernel/configs/sign.config linux/arch/arm64/configs/halium.config sfos-algiz.config
%define kernel_env KCONFIG_EXT_PREFIX=../kernel_device_modules-6.6/ DEVICE_MODULES_REL_DIR=../kernel_device_modules-6.6 DEVICE_MODULES_PATH='$(srctree)/$(DEVICE_MODULES_REL_DIR)' DEVCIE_MODULES_INCLUDE='-I$(DEVICE_MODULES_PATH)/include' TARGET_BUILD_VARIANT=userdebug

# Linux kernel source directory, objects next to it for the module trees
%define source_directory linux
%define out_directory out

# Build modules
%define build_modules 1

# Device and MediaTek module trees, in dependency order. The wlan, bt and
# fm trees are the per-chip flavour dirs, their parents build every chip.
# fpsgo_cus and sched_cus are left out: they link prebuilt objects with
# zstd compressed debug info and force -flto, which need lld.
%define kernel_external_modules kernel_device_modules-6.6 vendor/mediatek/kernel_modules/connectivity/conninfra vendor/mediatek/kernel_modules/connectivity/connfem vendor/mediatek/kernel_modules/connectivity/wlan/adaptor/build/connac2x vendor/mediatek/kernel_modules/connectivity/wlan/core/gen4m/build/connac2x/6877 vendor/mediatek/kernel_modules/connectivity/bt/mt66xx/6877 vendor/mediatek/kernel_modules/connectivity/fmradio/Build/connac2x vendor/mediatek/kernel_modules/connectivity/gps/data_link/plat/v030 vendor/mediatek/kernel_modules/gpu
%define kernel_modules_list kernel-modules.list

# Build Image
%define build_Image 1

# Apply Patches
%define apply_patches 1

%define build_vendor_boot 1

#Device Info
%define deviceinfo_kernel_cmdline bootopt=64S3,32N2,64N2 androidboot.serialconsole=0 systempart=/dev/mapper/system
%define deviceinfo_bootimg_prebuilt_dtb volla-algiz.dtb
%define deviceinfo_ramdisk_compression gzip
%define deviceinfo_flash_pagesize 4096
%define deviceinfo_flash_offset_base 0x0
%define deviceinfo_flash_offset_kernel 0x40080000
%define deviceinfo_flash_offset_ramdisk 0x51100000
%define deviceinfo_flash_offset_tags 0x47c80000
%define deviceinfo_flash_offset_dtb 0x47c80000
%define deviceinfo_bootimg_qcdt false
%define deviceinfo_bootimg_header_version 4
%define deviceinfo_bootimg_has_init_boot_partition true
%define deviceinfo_bootimg_partition_size 41943040
%define deviceinfo_bootimg_os_version 16
%define deviceinfo_bootimg_os_patch_level 2026-07
%define deviceinfo_rootfs_image_sector_size 4096
%define deviceinfo_halium_version 15
%define deviceinfo_kernel_disable_modules false

Version:        6.6.138
Release:        1

%include kernel-adaptation-simplified/kernel-adaptation-simplified.inc
