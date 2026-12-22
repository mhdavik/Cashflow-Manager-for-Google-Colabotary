import datetime
import pytz
import time
import json
from IPython.display import clear_output
from google.colab import drive

drive.mount('/content/drive')
lokasi = "/content/drive/MyDrive/cashflow.json"

def load_data():
  try:
    with open(lokasi, "r") as f:
      return json.load(f)
  except FileNotFoundError:
      return []
  except json.JSONDecodeError:
      print("|File Data Riwayat Rusak, Program berjalan dengan data kosong|")
      return []

def save_data(riwayat):
  with open(lokasi, "w") as f:
    json.dump(riwayat, f, indent=2)

riwayat = load_data()

def keterangan_waktu():
  wib = pytz.timezone('Asia/Jakarta')
  waktu = datetime.datetime.now(wib).strftime("%d/%m/%Y %H:%M:%S")
  return waktu

def input_nominal(pesan):
  while True:
    try:
      nominal = int(input(pesan))
      if nominal == 0:
        return None
      elif nominal > 0:
        return nominal
      else:
        print("|Nominal harus lebih dari Rp 0|")
    except ValueError:
      print("|Mohon masukkan angka yang valid|")

def input_kategori(pesan):
  while True:
    kategori = input(pesan).strip()
    if kategori == "0":
      return None
    elif kategori != "":
      return kategori
    print("|Kategori tidak boleh kosong|")

def hitung_saldo(riwayat):
  saldo = 0
  for t in riwayat:
    if t["jenis"] == "masuk":
      saldo += t["nominal"]
    else:
      saldo -= t["nominal"]
  return saldo

def tambah_pemasukan(riwayat):
  print("\n---- Menu Pemasukan ----\n-ketik 0 untuk kembali-\n------------------------")
  nominal = input_nominal("Masukkan Nominal: ")
  if nominal is None:
    return
  ket_waktu = keterangan_waktu()
  riwayat.append({"jenis" : "masuk", "nominal" : nominal, "kategori" : "pemasukan", "ket_waktu": ket_waktu})
  save_data(riwayat)
  print(f"Pemasukan sebesar Rp{nominal:,} dicatat pada {ket_waktu}")

def lihat_saldo(riwayat):
  print("\n----- Menu Saldo -----")
  print(f"Saldo anda: Rp{hitung_saldo(riwayat):,}")
  pemasukan_terakhir = None
  for t in reversed(riwayat):
    if t["jenis"] == "masuk":
      pemasukan_terakhir = t["ket_waktu"]
      break
  if pemasukan_terakhir:
    print(f"Terakhir kali menambahkan pemasukan pada {pemasukan_terakhir}")
  else:
    print("Belum ada pemasukan yang dicatat")

def tambah_pengeluaran(riwayat):
  print("\n---- Menu Pengeluaran ----\n--ketik 0 untuk kembali--\n--------------------------")
  nominal = input_nominal("Masukkan Nominal: ")
  if nominal is None:
    return
  kategori = input_kategori("Kategori: ")
  if kategori is None:
    return
  if nominal > hitung_saldo(riwayat):
    print("Saldo anda tidak cukup, silahkan menambah pemasukan terlebih dahulu")
  else:
    ket_waktu = keterangan_waktu()
    riwayat.append({"jenis" : "keluar", "nominal" : nominal, "kategori" : kategori, "ket_waktu": ket_waktu})
    save_data(riwayat)
    print(f"Pengeluaran sebesar Rp{nominal:,} dicatat pada {ket_waktu}")

def lihat_riwayat(riwayat):
  print("\n---- Menu Riwayat ----")
  if not riwayat:
    print("Belum ada transaksi")
  else:
    for t in riwayat:
      print(f"[{t['ket_waktu']}] [{t['jenis'].upper()}] Rp{t['nominal']:>10,} | {t['kategori']} ")

while True:
  print("\n----Cashflow Manager----")
  print("1. Tambahkan Pemasukan")
  print("2. Tambahkan Pengeluaran")
  print("3. Lihat Saldo")
  print("4. Lihat Riwayat")
  print("5. Keluar")
  print("9. Bersihkan Terminal")
  pilih_menu = input("Pilih Menu: ")

  if pilih_menu == "1" or pilih_menu == "1.":
    tambah_pemasukan(riwayat)
  elif pilih_menu == "2" or pilih_menu == "2.":
    tambah_pengeluaran(riwayat)
  elif pilih_menu == "3" or pilih_menu == "3.":
    lihat_saldo(riwayat)
  elif pilih_menu == "4" or pilih_menu == "4.":
    lihat_riwayat(riwayat)
  elif pilih_menu == "5" or pilih_menu == "5.":
    break
  elif pilih_menu == "9" or pilih_menu == "9.":
    clear_output()
    time.sleep(0.5)
  else:
    print("Menu tidak valid")
