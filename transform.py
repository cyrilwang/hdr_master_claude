import rawpy
import numpy as np
import imageio
import subprocess
import os

def process_canon_raw(input_path, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    filename = os.path.splitext(os.path.basename(input_path))[0]
    
    # 1. 讀取 RAW 並進行初步線性轉換 (優化色彩科學)
    with rawpy.imread(input_path) as raw:
        # 使用 sRGB 色彩空間輸出，確保相容性
        rgb_16 = raw.postprocess(
            use_camera_wb=True, 
            no_auto_bright=True, 
            output_bps=16, 
            gamma=(1,1),
            highlight_mode=rawpy.HighlightMode.Blend,
            output_color=rawpy.ColorSpace.sRGB
        )
    
    # 2. 自動曝光計算 (Auto-Exposure Calculation)
    percentile_999 = np.percentile(rgb_16, 99.9)
    scaling_factor = 65535.0 / percentile_999
    
    rgb_16_scaled = (rgb_16.astype(np.float32) * scaling_factor).clip(0, 65535).astype(np.uint16)
    
    # 暫存 16-bit TIFF
    temp_tiff = f"{filename}_temp.tiff"
    imageio.imsave(temp_tiff, rgb_16_scaled)

    # 3. 生成 SDR JPG (優化色彩還原，去除白霧感)
    jpg_output = os.path.join(output_dir, f"{filename}_SDR.jpg")
    sdr_cmd = [
        'ffmpeg', '-i', temp_tiff,
        '-vf', (
            'setparams=color_primaries=bt709:color_trc=linear:colorspace=bt709, '
            # desat=0: 停止高光去飽和，保留鮮豔色彩
            'tonemap=tonemap=mobius:peak=1.5:param=0.5:desat=0, '
            'zscale=p=709:t=709:m=709:d=error_diffusion, '
            # 提高飽和度與 Gamma，模仿 Canon 相機直出的討喜色彩與對比
            'eq=contrast=1.1:brightness=-0.01:saturation=1.3:gamma=1.1, '
            'format=yuv420p'
        ),
        '-q:v', '1', '-y', jpg_output
    ]

    subprocess.run(sdr_cmd)

    # 4. 生成 HDR AVIF (10-bit PQ)
    avif_output = os.path.join(output_dir, f"{filename}_HDR.avif")
    hdr_cmd = [
        'ffmpeg', '-i', temp_tiff,
        '-pix_fmt', 'yuv420p10le',
        '-color_primaries', 'bt2020', '-color_trc', 'smpte2084', '-colorspace', 'bt2020nc',
        '-c:v', 'libaom-av1', '-crf', '20', '-y', avif_output
    ]
    subprocess.run(hdr_cmd)

    # 清理暫存檔 (暫時註解以供分析)
    # os.remove(temp_tiff)

# 執行範例
output_path = '/mnt/c/Users/cyril/hdr_master_gemini_output'
process_canon_raw('samples/C_R6M2_0006326.CR3', output_path)
