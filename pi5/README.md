# Raspberry Pi 5 deployment

The Pi runs the locked Stage 3 MLP on its CPU using Python 3's standard library. Copy the `pi5` folder as a unit so `predict.py` can find `model.json` and `reference.csv`.

## What runs on the Pi

`model.json` contains the trained preprocessing values, weights and biases exported from `checkpoints/stage3/finalist.joblib`. For each input row, `predict.py` does the following.

1. Reads 11 player statistics, fills in missing values with the fitted training medians, and standardizes the values with the fitted scaler.
2. Runs the MLP forward pass through 64 and 32 hidden neurons with ReLU, using the checkpoint's 2,980 weights and biases.
3. Converts the four output scores into probabilities and returns the position with the highest probability.

In verification mode, the 11 statistics from each row in `reference.csv` go through the model. The script then compares its computed class and probabilities with the saved scikit-learn outputs for that row.

## 1. Image the microSD card on Windows

1. Insert the Pi's microSD card into your computer and open **Raspberry Pi Imager** from the Start menu. It is already installed on this Windows computer. [Raspberry Pi Imager download](https://www.raspberrypi.com/software/)
2. In **Device**, select **Raspberry Pi 5**. In **OS**, choose **Raspberry Pi OS Lite (64-bit)** under **Raspberry Pi OS (other)**. If you prefer to use a monitor and desktop, choose **Raspberry Pi OS (64-bit)** instead. Both run the deployment.
3. In **Storage**, select the microSD card. **Writing the image erases the selected card.** Check the drive and back up anything on the card that you need.
4. In **Customisation**, set the hostname to `ds3000-pi`, set your location, and create the user `dsstudent` with a password. Enter your Wi-Fi details unless you're using Ethernet. Under **Remote access**, enable **SSH** and select **Use password authentication**. The commands below use this hostname and username.
5. Write the image and wait for Imager to finish verifying it. Eject the card, insert it into the Pi, connect Ethernet if using it, then plug in the Pi's USB-C power supply. Let it finish its first boot. [Official imaging and first-boot instructions](https://www.raspberrypi.com/documentation/computers/getting-started.html)

## 2. Copy the code from Windows to the Pi

Put the Pi and your Windows computer on the same network. In the VS Code PowerShell terminal, open the project root, the folder containing `pi5` and the [project notebook](../DS3000_Project_Group07.ipynb). Run these two commands in order. The first copies the files and the second opens a terminal on the Pi.

```powershell
scp -r .\pi5 dsstudent@ds3000-pi.local:~/
ssh dsstudent@ds3000-pi.local
```

Use the password from Imager. SSH hides the characters while you type. If `ds3000-pi.local` cannot be found, use the Pi's IP address in both commands. You can find it in your router's connected devices or by running `hostname -I` on the Pi with a monitor and keyboard. If the network blocks device-to-device traffic, you can boot the desktop edition, copy the `pi5` folder from a USB drive to your home folder, and open Terminal on the Pi. [Official SSH and file transfer instructions](https://www.raspberrypi.com/documentation/computers/remote-access.html)

## 3. Run the model and save the Pi results

Run this in the Pi terminal.

```bash
cd ~/pi5 && python3 predict.py 2>&1 | tee pi5-results.txt
```

Look for **723/723** held-out prediction agreement and **VERIFICATION PASSED**. Run the following in Windows PowerShell to copy the log back.

The five displayed examples are sampled from the 723 reference rows each run. Their row numbers can change while the full agreement check still covers every row. The 1,000 timing calls cycle through the same 723 inputs so the benchmark exercises multiple players.

```powershell
scp dsstudent@ds3000-pi.local:~/pi5/pi5-results.txt .
```

Use the Pi's actual output for section 19 of the project notebook. The deployment evidence covers these rubric items.

| Rubric item | What to show |
| --- | --- |
| On-device inference | The log identifies the device and records the locked checkpoint hash. Run the one-player example below to show the MLP predicting from player statistics. |
| Numerical agreement | Report the number of matching classes out of 723 and the maximum absolute probability difference across the four classes. The verification threshold is `1e-10`. |
| Latency and resources | Report median and 95th-percentile latency over 1,000 single-row calls on the Pi. Timing starts after the model and inputs are loaded, and includes preprocessing, the forward pass and class selection. Report exported model size and peak RAM for the process, which includes Python and the verification data. |
| Edge suitability | The small model runs offline on the Pi's CPU with standard Python. The application still needs a source for the 11 player statistics. A real deployment would also need to account for the time and resources to collect those statistics. |

## Predict from a CSV

Run these commands from `~/pi5` to make a one-player CSV containing only the 11 input statistics, then feed it to the MLP. You can edit the numbers and rerun it. Keep the same column names and units, for example height in centimetres and pass success on a 0–100 scale. A blank value uses the fitted training median.

```bash
head -n 2 reference.csv | cut -d, -f1-11 > example.csv
cat example.csv
python3 predict.py --csv example.csv
```

## Reproduce the export on a development computer

`export_model.py` reads the repository's `checkpoints/stage3/finalist.joblib` and verifies that it matches the notebook's saved labels for the frozen test split. It exports the trained medians, scaler, MLP weights and biases, along with reference probabilities for the same rows. Use the scikit-learn version that saved this checkpoint (1.9.0) and NumPy 2.4.6 when regenerating the files. The export also needs pandas, SciPy and joblib. From the project root with those packages installed, run `python pi5/export_model.py`. The Pi runs only `predict.py` and reads the exported files.
