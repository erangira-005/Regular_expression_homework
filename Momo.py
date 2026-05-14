import re

# All your SMS message texts go here, one per line inside the triple quotes
messages = """
You have received 2000 RWF from Jane Smith (*********013) on your mobile money account at 2024-05-10 16:30:51. Message from sender: . Your new balance:2000 RWF. Financial Transaction Id: 76662021700.
TxId: 73214484437. Your payment of 1,000 RWF to Jane Smith 12845 has been completed at 2024-05-10 16:31:39. Your new balance: 1,000 RWF. Fee was 0 RWF.
TxId: 51732411227. Your payment of 600 RWF to Samuel Carter 95464 has been completed at 2024-05-10 21:32:32. Your new balance: 400 RWF. Fee was 0 RWF.
A bank deposit of 40000 RWF has been added to your mobile money account at 2024-05-11 18:43:49. Your NEW BALANCE :40400 RWF.
TxId: 17818959211. Your payment of 2,000 RWF to Samuel Carter 14965 has been completed at 2024-05-11 18:48:42. Your new balance: 38,400 RWF. Fee was 0 RWF.
10000 RWF transferred to Samuel Carter (250791666666) from 36521838 at 2024-05-11 20:34:47 . Fee was: 100 RWF. New balance: 28300 RWF.
1000 RWF transferred to Samuel Carter (250790777777) from 36521838 at 2024-05-12 03:47:33 . Fee was: 20 RWF. New balance: 27280 RWF.
Your payment of 2000 RWF to Airtime with token has been completed at 2024-05-12 11:41:28. Fee was 0 RWF. Your new balance: 25280 RWF .
TxId: 45434420466. Your payment of 10,900 RWF to Jane Smith 59543 has been completed at 2024-05-12 13:26:13. Your new balance: 14,380 RWF. Fee was 0 RWF.
TxId: 82113964658. Your payment of 3,500 RWF to Alex Doe 43810 has been completed at 2024-05-12 13:34:25. Your new balance: 10,880 RWF. Fee was 0 RWF.
TxId: 26614842768. Your payment of 1,000 RWF to Robert Brown 41193 has been completed at 2024-05-12 17:58:15. Your new balance: 9,880 RWF. Fee was 0 RWF.
TxId: 70497610538. Your payment of 5,000 RWF to Linda Green 75028 has been completed at 2024-05-12 18:08:58. Your new balance: 4,880 RWF. Fee was 0 RWF.
1700 RWF transferred to Samuel Carter (250788999999) from 36521838 at 2024-05-12 19:23:50 . Fee was: 100 RWF. New balance: 3080 RWF.
2000 RWF transferred to Alex Doe (250791666666) from 36521838 at 2024-05-12 20:49:30 . Fee was: 100 RWF. New balance: 980 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-14 09:10:29. Your NEW BALANCE :5980 RWF.
1800 RWF transferred to Robert Brown (250788999999) from 36521838 at 2024-05-14 09:11:32 . Fee was: 100 RWF. New balance: 4080 RWF.
2500 RWF transferred to Jane Smith (250791666666) from 36521838 at 2024-05-14 09:27:40 . Fee was: 100 RWF. New balance: 1480 RWF.
500 RWF transferred to Samuel Carter (250790777777) from 36521838 at 2024-05-14 14:01:57 . Fee was: 20 RWF. New balance: 960 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-14 19:06:03. Your NEW BALANCE :5960 RWF.
1800 RWF transferred to Alex Doe (250791666666) from 36521838 at 2024-05-14 19:21:16 . Fee was: 100 RWF. New balance: 4060 RWF.
You have received 25000 RWF from Samuel Carter (*********013) on your mobile money account at 2024-05-14 20:57:36. Message from sender: . Your new balance:29060 RWF.
A transaction of 25000 RWF by DIRECT PAYMENT LTD on your MOMO account was successfully completed at 2024-05-14 21:01:00. Your new balance:4060 RWF. Fee was 0 RWF.
TxId: 24227321992. Your payment of 1,600 RWF to Linda Green 14166 has been completed at 2024-05-14 21:29:01. Your new balance: 2,460 RWF. Fee was 0 RWF.
TxId: 18249226395. Your payment of 2,000 RWF to Alex Doe 23199 has been completed at 2024-05-14 21:29:35. Your new balance: 460 RWF. Fee was 0 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-15 09:13:09. Your NEW BALANCE :5460 RWF.
TxId: 98755359894. Your payment of 1,800 RWF to Alex Doe 73050 has been completed at 2024-05-15 09:16:32. Your new balance: 3,660 RWF. Fee was 0 RWF.
700 RWF transferred to Jane Smith (250790777777) from 36521838 at 2024-05-15 15:23:28 . Fee was: 20 RWF. New balance: 2940 RWF.
1500 RWF transferred to Robert Brown (250788999999) from 36521838 at 2024-05-15 18:04:03 . Fee was: 100 RWF. New balance: 1340 RWF.
TxId: 65789139357. Your payment of 1,000 RWF to Alex Doe 46904 has been completed at 2024-05-15 20:38:44. Your new balance: 340 RWF. Fee was 0 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-15 23:17:44. Your NEW BALANCE :5340 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-15 23:20:36. Your NEW BALANCE :10340 RWF.
2800 RWF transferred to Linda Green (250788999999) from 36521838 at 2024-05-15 23:59:11 . Fee was: 100 RWF. New balance: 7440 RWF.
1300 RWF transferred to Linda Green (250789888888) from 36521838 at 2024-05-16 02:03:20 . Fee was: 100 RWF. New balance: 6040 RWF.
TxId: 16913786322. Your payment of 2,150 RWF to Linda Green 20428 has been completed at 2024-05-16 21:35:36. Your new balance: 3,890 RWF. Fee was 0 RWF.
1500 RWF transferred to Jane Smith (250790777777) from 36521838 at 2024-05-17 10:35:37 . Fee was: 100 RWF. New balance: 2290 RWF.
1500 RWF transferred to Jane Smith (250791666666) from 36521838 at 2024-05-17 18:49:21 . Fee was: 100 RWF. New balance: 690 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-18 08:11:36. Your NEW BALANCE :5690 RWF.
TxId: 30173936259. Your payment of 1,500 RWF to Robert Brown 52128 has been completed at 2024-05-18 08:15:31. Your new balance: 4,190 RWF. Fee was 0 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-18 08:48:00. Your NEW BALANCE :9190 RWF.
TxId: 38084447123. Your payment of 6,000 RWF to Jane Smith 48045 has been completed at 2024-05-18 08:48:28. Your new balance: 3,190 RWF. Fee was 0 RWF.
You have received 1400 RWF from Linda Green (*********704) on your mobile money account at 2024-05-19 01:49:09. Your new balance:4590 RWF.
500 RWF transferred to Robert Brown (250791666666) from 36521838 at 2024-05-20 09:32:49 . Fee was: 20 RWF. New balance: 4070 RWF.
TxId: 32894434269. Your payment of 1,500 RWF to Jane Smith 61445 has been completed at 2024-05-20 16:55:34. Your new balance: 2,570 RWF. Fee was 0 RWF.
1500 RWF transferred to Robert Brown (250789888888) from 36521838 at 2024-05-20 17:05:45 . Fee was: 100 RWF. New balance: 970 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-20 17:45:23. Your NEW BALANCE :5970 RWF.
1000 RWF transferred to Jane Smith (250788999999) from 36521838 at 2024-05-20 17:45:59 . Fee was: 20 RWF. New balance: 4950 RWF.
1500 RWF transferred to Samuel Carter (250791666666) from 36521838 at 2024-05-21 14:38:14 . Fee was: 100 RWF. New balance: 3350 RWF.
1700 RWF transferred to Jane Smith (250788999999) from 36521838 at 2024-05-21 17:42:48 . Fee was: 100 RWF. New balance: 1550 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-21 18:15:06. Your NEW BALANCE :6550 RWF.
5000 RWF transferred to Jane Smith (250789888888) from 36521838 at 2024-05-21 18:15:41 . Fee was: 100 RWF. New balance: 1450 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-22 13:44:11. Your NEW BALANCE :6450 RWF.
TxId: 61189493387. Your payment of 3,500 RWF to Robert Brown 61316 has been completed at 2024-05-22 13:44:59. Your new balance: 2,950 RWF. Fee was 0 RWF.
TxId: 37467134419. Your payment of 1,800 RWF to Robert Brown 28481 has been completed at 2024-05-23 09:51:43. Your new balance: 1,150 RWF. Fee was 0 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-24 11:43:17. Your NEW BALANCE :6150 RWF.
1800 RWF transferred to Jane Smith (250791666666) from 36521838 at 2024-05-24 11:43:58 . Fee was: 100 RWF. New balance: 4250 RWF.
TxId: 12131092250. Your payment of 1,000 RWF to Samuel Carter 98117 has been completed at 2024-05-24 13:10:41. Your new balance: 3,250 RWF. Fee was 0 RWF.
TxId: 35617026753. Your payment of 1,500 RWF to Alex Doe 22692 has been completed at 2024-05-24 16:41:03. Your new balance: 1,750 RWF. Fee was 0 RWF.
1600 RWF transferred to Samuel Carter (250791666666) from 36521838 at 2024-05-24 18:18:36 . Fee was: 100 RWF. New balance: 50 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-24 23:04:07. Your NEW BALANCE :5050 RWF.
TxId: 59168184137. Your payment of 2,000 RWF to Alex Doe 14717 has been completed at 2024-05-24 23:07:44. Your new balance: 3,050 RWF. Fee was 0 RWF.
TxId: 47570656030. Your payment of 2,000 RWF to Samuel Carter 23701 has been completed at 2024-05-25 04:54:54. Your new balance: 1,050 RWF. Fee was 0 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-25 11:18:40. Your NEW BALANCE :6050 RWF.
TxId: 95960893947. Your payment of 2,000 RWF to Samuel Carter 19954 has been completed at 2024-05-25 11:19:23. Your new balance: 4,050 RWF. Fee was 0 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-25 17:18:07. Your NEW BALANCE :9050 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-25 17:19:48. Your NEW BALANCE :14050 RWF.
TxId: 43786042083. Your payment of 9,300 RWF to Jane Smith 15975 has been completed at 2024-05-25 17:20:20. Your new balance: 4,750 RWF. Fee was 0 RWF.
TxId: 51199793551. Your payment of 2,000 RWF to Samuel Carter 24729 has been completed at 2024-05-25 19:50:55. Your new balance: 2,750 RWF. Fee was 0 RWF.
TxId: 90057863776. Your payment of 1,000 RWF to Jane Smith 55799 has been completed at 2024-05-25 23:47:53. Your new balance: 1,750 RWF. Fee was 0 RWF.
A bank deposit of 25000 RWF has been added to your mobile money account at 2024-05-26 02:06:45. Your NEW BALANCE :26750 RWF.
You Abebe Chala CHEBUDIE (*********036) have via agent: Agent Sophia (250790777777), withdrawn 20000 RWF from your mobile money account: 36521838 at 2024-05-26 02:10:27. Your new balance: 6400 RWF. Fee paid: 350 RWF.
1500 RWF transferred to Jane Smith (250791666666) from 36521838 at 2024-05-26 02:24:44 . Fee was: 100 RWF. New balance: 4800 RWF.
Your payment of 4000 RWF to MTN Cash Power with token 72962-79980-44699-06073 has been completed at 2024-05-26 13:31:00. Fee was 0 RWF. Your new balance: 800 RWF .
A bank deposit of 25000 RWF has been added to your mobile money account at 2024-05-26 14:49:08. Your NEW BALANCE :25800 RWF.
25000 RWF transferred to Samuel Carter (250789888888) from 36521838 at 2024-05-26 14:51:13 . Fee was: 250 RWF. New balance: 550 RWF.
A bank deposit of 10000 RWF has been added to your mobile money account at 2024-05-26 15:44:53. Your NEW BALANCE :10550 RWF.
10000 RWF transferred to Samuel Carter (250791666666) from 36521838 at 2024-05-26 16:01:09 . Fee was: 100 RWF. New balance: 450 RWF.
A bank deposit of 10000 RWF has been added to your mobile money account at 2024-05-26 17:18:51. Your NEW BALANCE :10450 RWF.
TxId: 65035082869. Your payment of 8,000 RWF to Jane Smith 51116 has been completed at 2024-05-26 17:19:28. Your new balance: 2,450 RWF. Fee was 0 RWF.
TxId: 23112980564. Your payment of 2,000 RWF to Robert Brown 11803 has been completed at 2024-05-26 18:46:37. Your new balance: 450 RWF. Fee was 0 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-27 07:57:08. Your NEW BALANCE :5450 RWF.
TxId: 97391079490. Your payment of 1,700 RWF to Samuel Carter 71141 has been completed at 2024-05-27 08:01:47. Your new balance: 3,750 RWF. Fee was 0 RWF.
1500 RWF transferred to Jane Smith (250789888888) from 36521838 at 2024-05-27 14:45:58 . Fee was: 100 RWF. New balance: 2150 RWF.
Your payment of 2000 RWF to Airtime with token has been completed at 2024-05-27 18:40:46. Fee was 0 RWF. Your new balance: 150 RWF .
A bank deposit of 30000 RWF has been added to your mobile money account at 2024-05-28 07:21:39. Your NEW BALANCE :30150 RWF.
27000 RWF transferred to Samuel Carter (250791666666) from 36521838 at 2024-05-28 07:22:45 . Fee was: 250 RWF. New balance: 2900 RWF.
TxId: 28021128029. Your payment of 1,500 RWF to Alex Doe 44654 has been completed at 2024-05-28 17:34:02. Your new balance: 1,400 RWF. Fee was 0 RWF.
You have received 200 RWF from Linda Green (*********691) on your mobile money account at 2024-05-29 14:00:51. Your new balance:1600 RWF.
A bank deposit of 15000 RWF has been added to your mobile money account at 2024-05-29 17:18:18. Your NEW BALANCE :16600 RWF.
10000 RWF transferred to Alex Doe (250791666666) from 36521838 at 2024-05-29 17:19:05 . Fee was: 100 RWF. New balance: 6500 RWF.
6000 RWF transferred to Alex Doe (250788999999) from 36521838 at 2024-05-29 19:08:37 . Fee was: 100 RWF. New balance: 400 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-30 12:13:58. Your NEW BALANCE :5400 RWF.
TxId: 59054859038. Your payment of 1,800 RWF to Jane Smith 39230 has been completed at 2024-05-30 12:14:29. Your new balance: 3,600 RWF. Fee was 0 RWF.
1200 RWF transferred to Jane Smith (250789888888) from 36521838 at 2024-05-30 17:03:08 . Fee was: 100 RWF. New balance: 2300 RWF.
1500 RWF transferred to Robert Brown (250791666666) from 36521838 at 2024-05-30 19:06:00 . Fee was: 100 RWF. New balance: 700 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-05-31 09:39:09. Your NEW BALANCE :5700 RWF.
TxId: 49894890981. Your payment of 1,700 RWF to Linda Green 61690 has been completed at 2024-05-31 09:39:36. Your new balance: 4,000 RWF. Fee was 0 RWF.
TxId: 36362293540. Your payment of 1,500 RWF to Jane Smith 80677 has been completed at 2024-05-31 12:57:20. Your new balance: 2,500 RWF. Fee was 0 RWF.
1000 RWF transferred to Linda Green (250788999999) from 36521838 at 2024-05-31 15:39:56 . Fee was: 20 RWF. New balance: 1480 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-06-01 01:28:58. Your NEW BALANCE :6480 RWF.
1500 RWF transferred to Samuel Carter (250789888888) from 36521838 at 2024-06-01 01:43:33 . Fee was: 100 RWF. New balance: 4880 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-06-01 11:28:55. Your NEW BALANCE :9880 RWF.
5000 RWF transferred to Jane Smith (250790777777) from 36521838 at 2024-06-01 11:30:05 . Fee was: 100 RWF. New balance: 4780 RWF.
TxId: 38069282043. Your payment of 4,050 RWF to Jane Smith 20505 has been completed at 2024-06-01 14:35:41. Your new balance: 730 RWF. Fee was 0 RWF.
A bank deposit of 15000 RWF has been added to your mobile money account at 2024-06-01 19:46:10. Your NEW BALANCE :15730 RWF.
TxId: 66215693108. Your payment of 1,000 RWF to Samuel Carter 81957 has been completed at 2024-06-01 19:46:46. Your new balance: 14,730 RWF. Fee was 0 RWF.
TxId: 37706238756. Your payment of 900 RWF to Robert Brown 96964 has been completed at 2024-06-01 19:48:05. Your new balance: 13,830 RWF. Fee was 0 RWF.
10000 RWF transferred to Alex Doe (250790777777) from 36521838 at 2024-06-01 19:49:38 . Fee was: 100 RWF. New balance: 3730 RWF.
TxId: 22989641020. Your payment of 1,500 RWF to Linda Green 38423 has been completed at 2024-06-01 19:51:37. Your new balance: 2,230 RWF. Fee was 0 RWF.
2000 RWF transferred to Alex Doe (250790777777) from 36521838 at 2024-06-02 17:28:41 . Fee was: 100 RWF. New balance: 130 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-06-02 20:56:47. Your NEW BALANCE :5130 RWF.
TxId: 28025360855. Your payment of 2,000 RWF to Alex Doe 65474 has been completed at 2024-06-02 21:10:45. Your new balance: 3,130 RWF. Fee was 0 RWF.
1500 RWF transferred to Robert Brown (250788999999) from 36521838 at 2024-06-03 09:24:24 . Fee was: 100 RWF. New balance: 1530 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-06-03 13:08:48. Your NEW BALANCE :6530 RWF.
TxId: 32615649069. Your payment of 3,500 RWF to Jane Smith 14003 has been completed at 2024-06-03 13:10:42. Your new balance: 3,030 RWF. Fee was 0 RWF.
1500 RWF transferred to Alex Doe (250791666666) from 36521838 at 2024-06-03 13:32:11 . Fee was: 100 RWF. New balance: 1430 RWF.
A bank deposit of 5000 RWF has been added to your mobile money account at 2024-06-03 15:32:37. Your NEW BALANCE :6430 RWF.
1500 RWF transferred to Linda Green (250790777777) from 36521838 at 2024-06-03 15:33:15 . Fee was: 100 RWF. New balance: 4830 RWF.
"""

# ── Find all amounts received ─────────────────────────────────────────────────

total_received = 0

# Money received from a person
found = re.findall(r"You have received ([\d,]+) RWF from", messages)
for amount in found:
    total_received = total_received + int(amount.replace(",", ""))

# Money added from bank deposit
found = re.findall(r"A bank deposit of ([\d,]+) RWF has been added", messages)
for amount in found:
    total_received = total_received + int(amount.replace(",", ""))

# ── Find all amounts spent ────────────────────────────────────────────────────

total_spent = 0

# Payments and bills
found = re.findall(r"Your payment of ([\d,]+) RWF to", messages)
for amount in found:
    total_spent = total_spent + int(amount.replace(",", ""))

# Transfers sent to someone
found = re.findall(r"([\d,]+) RWF transferred to .+? from \d+", messages)
for amount in found:
    total_spent = total_spent + int(amount.replace(",", ""))

# Cash withdrawals
found = re.findall(r"withdrawn ([\d,]+) RWF from your mobile money account", messages)
for amount in found:
    total_spent = total_spent + int(amount.replace(",", ""))

# Third-party debits
found = re.findall(r"A transaction of ([\d,]+) RWF by .+? on your MOMO account", messages)
for amount in found:
    total_spent = total_spent + int(amount.replace(",", ""))

# ── Print results ─────────────────────────────────────────────────────────────

net = total_received - total_spent

print("========================================")
print("TOTAL RECEIVED: " + str(total_received) + " RWF")
print("TOTAL SPENT:    " + str(total_spent) + " RWF")
print("NET:            " + str(net) + " RWF")
print("========================================")
