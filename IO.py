import gspread
from google.oauth2.service_account import Credentials

scopes = ['https://spreadsheets.google.com/feeds','https://www.googleapis.com/auth/drive']
creds = Credentials.from_service_account_file('google_service_account.json', scopes=scopes)
client = gspread.authorize(creds)

def get_geometry():
    sheet = client.open("REV 9 Suspension")
    worksheet = sheet.worksheet("Hardpoints I/O in (m)")
    right_f = []
    left_f = []
    right_r = []
    left_r = []
    # x is left/right, y is forwards/backwards, z is up/down
    fx = worksheet.col_values(4)[1:]
    fy = worksheet.col_values(2)[1:]
    fz = worksheet.col_values(3)[1:]
    rx = worksheet.col_values(9)[1:]
    ry = worksheet.col_values(7)[1:]
    rz = worksheet.col_values(8)[1:]
    for i in range(len(fx)):
        if fx[i] and fy[i] and fz[i]:
            right_f.append([float(fx[i]), float(fy[i]), float(fz[i])])
            left_f.append([-float(fx[i]), float(fy[i]), float(fz[i])])
        else:
            right_f.append(None)
            left_f.append(None)
        if rx[i] and rx[i] and rz[i]:
            right_r.append([float(rx[i]), float(ry[i]), float(rz[i])])
            left_r.append([-float(rx[i]), float(ry[i]), float(rz[i])])
        else:
            right_r.append(None)
            left_r.append(None)
    return right_f, left_f, right_r, left_r