# Deployment

| | Local | Cloud demo |
|---|---|---|
| Purpose | Real use | Showing the product |
| USB camera (`0`, `1`, `2`) | Yes | No |
| Network camera (`http://`, `rtsp://`) | Yes | No |
| Group photo upload | Yes | Yes |
| Browser camera, single photo | Yes | Yes |
| Data | Kept in `data/attendance.db` | Temporary, separate for each visitor |

`APP_MODE=auto` chooses the cloud demo on Streamlit Community Cloud and Hugging Face
Spaces, and local mode everywhere else.

## Local

Install as described in [README.md](README.md), then:

```bash
streamlit run main.py --server.address localhost
```

### Network cameras

1. Connect the camera, or a phone with an IP camera app, to the same network as the computer.
2. Open the stream address in a browser or video player on that computer to test it.
3. Enter the address on the **Live attendance** page, or set it in `.env`:

   ```bash
   CAMERA_SOURCE=http://<device-ip>:<port>/video
   # or
   CAMERA_SOURCE=rtsp://<user>:<password>@<device-ip>:<port>/<path>
   ```

When the picture stops, the application reconnects up to `CAMERA_MAX_RECONNECTS` times,
waiting `CAMERA_RECONNECT_DELAY` seconds in between. If that fails, the page offers a group
photo instead. `http://` streams are not encrypted, so use a trusted network.

### Access from other computers

Without `--server.address localhost`, everyone on the network can open the application. If
you need that, set `OPERATOR_PASSCODE` and put a reverse proxy with HTTPS in front.
Browsers allow camera photos only over HTTPS or on `localhost`. The passcode is one shared
secret without a limit on attempts, so do not put real data on the public internet with it.

### Backup and updates

Stop the application and copy `data/attendance.db`. Do the same before an update.

## Streamlit Community Cloud

1. Push the repository to GitHub.
2. On <https://share.streamlit.io>, create an app from the repository with `main.py` as the
   main file.
3. Under **Advanced settings**, choose Python 3.12 or 3.13. Add settings there as secrets,
   for example:

   ```toml
   ORGANIZATION_NAME = "Demo Organization"
   LANDMARK_POINTS = "5"
   ```

4. Deploy. The first build compiles dlib and takes several minutes. `packages.txt` installs
   what it needs.

## Hugging Face Spaces

Hugging Face has deprecated its built-in Streamlit option, so this uses the included
`Dockerfile`. As of December 2026, creating a Docker Space needs a paid plan.

1. Create a Space and choose **Docker**.
2. Add this at the very top of `README.md` in the Space:

   ```yaml
   ---
   title: Face Attendance Suite
   sdk: docker
   app_port: 8501
   ---
   ```

3. Push the repository to the Space. Settings can be added as Space variables.
4. If uploads fail with error 403 inside the Space page, add the variable
   `STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION=false`. Do this only for the demo.

## Demo data

Each visitor to the cloud demo gets a separate temporary database, which is deleted after
their visit. Only use photos of people who agreed to it.

## Buyer checklist

- [ ] Read [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and choose the landmark model
      **before** enrolling anyone
- [ ] Install, then run `pytest`
- [ ] Copy `.env.example` to `.env`; set `APP_NAME`, `ORGANIZATION_NAME`,
      `OPERATOR_PASSCODE` and `TIMEZONE`
- [ ] Test the real camera in the real room, including distance and light
- [ ] If the blink check is on, test it with real people and with a printed photo
- [ ] Measure accuracy with your own photos and adjust `MATCH_THRESHOLD`
- [ ] Arrange consent, a privacy notice and a deletion period for face data
- [ ] Turn on disk encryption and set up backups of `data/attendance.db`
