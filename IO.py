import gspread
from google.oauth2.service_account import Credentials

scopes = ['https://spreadsheets.google.com/feeds','https://www.googleapis.com/auth/drive']
creds = Credentials.from_service_account_file('google_service_account.json', scopes=scopes)
client = gspread.authorize(creds)

def get_hardpoints():
    sheet = client.open("REV 9 Suspension")
    worksheet = sheet.worksheet("Hardpoints I/O")
    hardpoints = {}
    names= worksheet.col_values(1)[1:]
    xs = worksheet.col_values(2)[1:]
    ys = worksheet.col_values(3)[1:]
    zs = worksheet.col_values(4)[1:]
    for h in range(len(names)):
        hardpoints[names[h]] = [xs[h], ys[h], zs[h]]
    print(hardpoints)
    return hardpoints