# Prompts
Use a new chat for each method, with the same model every time.

## 1. Zero-shot
Label each patient message as reschedule, cancel, confirm or question.
Reply as: number, label. No explanation.

[paste the test messages]

## 2. Few-shot
Add this above the test messages:

"can't make it tomorrow, maybe friday?" -> reschedule
"please cancel my appointment" -> cancel
"yes I'll be there" -> confirm
"what time is my appointment?" -> question
"cancle it plz" -> cancel

## 3. RAG
For each test message, pick the 3 closest rows marked `example` in data.csv, then send:

Here are similar messages with their labels:
[3 examples]
Label this message: [message]

## Test messages
41. today not possible, tomorrow same time ok?
42. want to prepone, pain has increased. any earlier slot?
43. kal nahi aa paunga, parso rakh do
44. wrong time got booked, I needed afternoon
45. travelling on 3rd. give me some date after 6th
46. I booked twice by mistake, cancel the second one
47. aaj ka appointment cancel kar do
48. not coming today sorry
49. please take my name off the list
50. we have decided not to go ahead with the checkup
51. confirm my booking please
52. yep still on
53. no change, I am coming
54. ok noted, 10:30 it is
55. reached the clinic gate
56. kitna time lagega?
57. do you accept UPI
58. can reports be sent on whatsapp
59. is it the same doctor as last time?
60. what is the cancellation charge?
