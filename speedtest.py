import speedtest

def esegui_speedtest():
    st = speedtest.Speedtest()
    st.get_best_server()

    print("Eseguendo il test di download...")
    download_speed = st.download()
    print("Eseguendo il test di upload...")
    upload_speed = st.upload()
    ping = st.results.ping

    download_speed_mbps = download_speed / 1_000_000  # Converti da bit/s a Mbit/s
    upload_speed_mbps = upload_speed / 1_000_000      # Converti da bit/s a Mbit/s

    print(f"Velocità di download: {download_speed_mbps:.2f} Mbps")
    print(f"Velocità di upload: {upload_speed_mbps:.2f} Mbps")
    print(f"Ping: {ping:.2f} ms")

esegui_speedtest()
