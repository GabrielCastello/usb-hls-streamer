# Capture Card Stream

## Capture device video/audio identification
  
  ### List Video Devices
    ´´´v4l2-ctl --list-device´´´

  ### List device formats
    ´´´v4l2-ctl --device=/dev/video0 --list-formats-ext´´´


  ### Define video input device
    ´´´VID=/dev/v4l/by-id/usb-MACROSILICON_USB_Video-video-index0´´´

  ### List audio devices
    ´´´cat /proc/asound/cards´´´

  ### Define audio input device
    ´´´AUD=plughw:4,0´´´

  ### Set resolution/framerate
    ´´´v4l2-ctl -d "$VID" --set-fmt-video=width=1280,height=720,pixelformat=MJPG --set-parm=30´´´

## FFMPEG

  ### M3u8 stream encoding
    ´´´ffmpeg   -hide_banner -loglevel warning   -thread_queue_size 1024 -rtbufsize 256M   -f v4l2 -input_format mjpeg -framerate 30 -video_size 1280x720 -i "$VID"   -thread_queue_size 1024 -f alsa -i "$AUD"   -fflags +discardcorrupt -err_detect ignore_err -use_wallclock_as_timestamps 1   -map 0:v:0 -map 1:a:0   -c:v libx264 -preset veryfast -tune zerolatency -b:v 3000k -maxrate 3500k -bufsize 6000k   -c:a aac -b:a 128k -ac 2 -ar 48000   -g 60 -keyint_min 60 -sc_threshold 0   -hls_time 2 -hls_list_size 8   -hls_flags delete_segments+independent_segments+program_date_time   -hls_segment_type mpegts -hls_segment_filename "hls/seg%05d.ts"   -master_pl_name master.m3u8   hls/stream.m3u8´´´


## Python server

    ### Code
    ´´´cat > serve_hls.py <<'PY'
    from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
    import mimetypes, os
    mimetypes.add_type("application/vnd.apple.mpegurl", ".m3u8")
    mimetypes.add_type("video/mp2t", ".ts")
    os.chdir(os.path.dirname(__file__))
    class H(SimpleHTTPRequestHandler):
        def end_headers(self):
            if self.path.endswith(".m3u8"):
                self.send_header("Cache-Control","no-store")
            self.send_header("Access-Control-Allow-Origin","*")
            super().end_headers()
    ThreadingHTTPServer(("0.0.0.0", 8000), H).serve_forever()
    PY´´´

    ### Run
    ´´´python3 serve_hls.py´´´




## Utils

  ### MPV
    ´´´mpv http://127.0.0.1:8000/hls/stream.m3u8´´´

  ### USB connections log
    ´´´sudo dmesg | tail -n 80´´´

  ### List USB Bus Devices
    ´´´lsusb´´´

  ### List USB Bus Devices ports
    ´´´lsusb -t´´´

  ### Unstuck usb device
    ´´´echo -n 0000:13:00.4 | sudo tee /sys/bus/pci/drivers/xhci_hcd/unbind
    sleep 1
    echo -n 0000:13:00.4 | sudo tee /sys/bus/pci/drivers/xhci_hcd/bind´´´





