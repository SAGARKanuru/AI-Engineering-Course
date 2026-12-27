# Fictional customer help center for Video 11 (Acme Cloud is not a real company)
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
import sys
P = [("Acme Cloud Help Center", ["Acme Cloud is a fictional cloud hosting company used in the AI Engineering course. This help center answers common customer questions.", "Support is available 24/7 in chat. You can also email support@acme.example."]),
 ("Plans and pricing", ["Acme Cloud has three plans: Starter at $9 per month, Pro at $29 per month, and Business at $99 per month.", "Plans are billed monthly on your signup date. Annual plans get two months free.", "You can upgrade at any time. Upgrades are charged the difference for the rest of the month."]),
 ("Refunds", ["We refund duplicate charges and charges for days when the service was unavailable, if you ask within 30 days of the charge.", "Refunds go back to your original payment method within 5 to 7 business days.", "Every refund is reviewed by a member of the billing team. Annual plans are refunded pro rata after the first 30 days."]),
 ("Accounts and passwords", ["To reset your password, click Forgot password on the login page. We will email you a reset link, which expires after 1 hour.", "Turn on two-factor authentication in Settings, Security. Acme staff will never ask for your password."]),
 ("Outages and status", ["Live system status is shown at status.acme.example.", "Report urgent outages in chat. Our team responds to high priority tickets within 1 hour.", "If monthly uptime falls below 99.9 percent, you receive a 10 percent service credit on your next bill."]),
 ("Data export and cancellation", ["You can export all your data at any time from Settings, Export.", "When you cancel, your plan stays active until the end of the billing period. Your data is kept for 30 days after that, and then permanently deleted."])]
st = getSampleStyleSheet(); story = []
for i, (h, paras) in enumerate(P):
    story.append(Paragraph(h, st['Title'] if i == 0 else st['Heading1']))
    for p in paras: story += [Paragraph(p, st['BodyText']), Spacer(1, 8)]
    if i < len(P) - 1: story.append(PageBreak())
SimpleDocTemplate(sys.argv[1], pagesize=A4, title='Acme Cloud Help Center (sample)').build(story)
