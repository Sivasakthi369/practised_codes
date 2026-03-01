import random

knowledge_base = {
    "shipping": [
        "Your order will be shipped within 3-5 business days.",
        "Tracking information will be sent to your email address.",
        "Shipping costs vary based on location and order size.",
        "We offer expedited shipping for an additional fee.",
        "Please provide your order number to track your shipment.",
        "We ship internationally to select countries.",
        "Free shipping is available for orders over $50.",
    ],
    "returns": [
        "To initiate a return, please visit our website and follow the instructions.",
        "You have 30 days to return an item.",
        "Items must be in their original condition for a full refund.",
        "Return shipping is the customer's responsibility unless the item is defective.",
        "Refunds are processed within 7-10 business days after receiving the returned item.",
        "Certain items, like personalized products, are non-returnable.",
        "Please include your order number with your return for faster processing.",
    ],
    "order status": [
        "Please provide your order number so I can check the status.",
        "Your order is currently being processed.",
        "Your order has been shipped and is in transit.",
        "Your order has been delivered.",
        "There may be a delay in processing your order due to high volume.",
        "Your order is on hold. Please contact support for assistance.",
        "The order number you entered is not valid.",
    ],
    "payment": [
        "We accept Visa, Mastercard, and American Express.",
        "We also accept PayPal and Apple Pay.",
        "Payment is processed securely through our website.",
        "You can save your payment information for future purchases.",
        "We do not accept cash on delivery.",
        "Please ensure your billing address matches your payment method.",
        "For payment related issues, please contact your bank.",
    ],
    "hi": ["Hi, hello, good morning!", "Hello there! How can I assist you?", "Greetings!"],
    "warranty": [
        "Our products come with a one-year warranty.",
        "You can extend your warranty by purchasing a protection plan.",
        "The warranty covers manufacturing defects.",
        "Damage caused by misuse is not covered under warranty.",
        "Please register your product online to activate your warranty.",
        "To make a warranty claim, please provide your purchase receipt.",
        "Warranty details vary by product. Please check the product documentation.",
    ],
    "cancellation": [
        "To cancel an order, go to your order history and select 'Cancel'.",
        "Orders can only be canceled within 24 hours of placement.",
        "Once an order has been shipped, it cannot be canceled.",
        "You will receive a confirmation email after canceling your order.",
        "If you encounter issues cancelling, please contact support.",
        "Some personalized items cannot be cancelled.",
        "Refunds for cancelled orders are processed within 3-5 business days.",
    ],
    "discounts": [
        "We offer seasonal discounts and promotions. Check our website for the latest deals.",
        "Sign up for our newsletter to receive discount codes.",
        "Students and seniors receive a special discount.",
        "Bulk orders may qualify for a discount.",
        "We have a clearance section with discounted items.",
        "Discount codes can be applied at checkout.",
        "Certain products are excluded from discount promotions.",
    ],
    "technical support": [
        "For technical issues, please visit our help center or contact support.",
        "Try restarting your device and updating the software before reaching out to support.",
        "Please provide your device model and operating system for faster support.",
        "Our support team is available 24/7.",
        "You can find troubleshooting guides on our website.",
        "Remote assistance is available for complex technical issues.",
        "We offer phone support in multiple languages.",
    ],
    "store locations": [
        "You can find our stores in major cities. Visit our website for specific locations.",
        "Use our store locator tool to find the nearest branch.",
        "Store hours vary by location. Please check online.",
        "Some stores offer curbside pickup.",
        "We are opening new stores in the following cities: [list of cities].",
        "You can find store phone numbers on the store locator page.",
        "We offer in-store workshops and events. Check the store schedule.",
    ],
    "loyalty program": [
        "Join our loyalty program to earn points and get exclusive rewards.",
        "Members of our loyalty program receive early access to sales and promotions.",
        "Points can be redeemed for discounts or free products.",
        "You earn points for every dollar spent.",
        "There are different tiers in our loyalty program, each with unique benefits.",
        "Sign up for our loyalty program online or in-store.",
        "Loyalty points do not expire.",
    ],
    "gift cards": [
        "We offer gift cards in various denominations. They can be purchased online or in-store.",
        "Gift cards do not expire and can be used for any product purchase.",
        "You can check your gift card balance online.",
        "Gift cards cannot be returned or redeemed for cash.",
        "Gift cards can be sent via email or physical mail.",
        "You can personalize your gift card with a message.",
        "Gift cards can be used for online and in-store purchases.",
    ],
    "contact us": [
        "You can reach our support team via email at support@example.com or call +1234567890.",
        "For urgent inquiries, use our live chat feature on our website.",
        "Our phone support is available Monday to Friday, 9 AM to 5 PM.",
        "We aim to respond to emails within 24 hours.",
        "You can also contact us via social media.",
        "For press inquiries, please contact press@example.com.",
        "We value your feedback. Please fill out our contact form.",
    ],
    "business partnerships": [
        "We welcome business partnerships. Contact our corporate team at partnerships@example.com.",
        "Looking to collaborate? Fill out our partnership inquiry form on our website.",
        "We are interested in partnerships with distributors and retailers.",
        "We offer affiliate programs for online influencers.",
        "Please provide your company profile and proposal for partnership consideration.",
        "We review partnership proposals on a monthly basis.",
        "We seek partnerships that align with our brand values.",
    ],
    "account issues": [
        "If you're having trouble logging in, try resetting your password.",
        "For account security concerns, contact our support team immediately.",
        "Your account may be locked due to multiple failed login attempts.",
        "Please verify your email address to activate your account.",
        "You can update your account information in your profile settings.",
        "If you forgot your username, please contact support.",
        "We take account security seriously. Please use a strong password.",
    ],
    "product information": [
        "Detailed product specifications are available on our website.",
        "Please provide the product name or model number.",
        "We have a wide range of products to suit your needs.",
        "New products are added to our catalog regularly.",
        "You can compare products side by side on our website.",
        "Product reviews are available on the product page.",
        "Product availability may vary by location.",
    ],
    "ok":["thank you.",
           ]
}

def get_response(user_input):
    user_input = user_input.lower()
    for key in knowledge_base:
        if key in user_input:
            return random.choice(knowledge_base[key])

    return "I'm sorry, I don't understand your question. Can you rephrase it?"


print("Welcome to our customer support chatbot!")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    response = get_response(user_input)
    print("Bot:", response)
