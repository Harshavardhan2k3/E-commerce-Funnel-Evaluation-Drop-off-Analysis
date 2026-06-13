import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Ensure we get the exact same data every time we run it
np.random.seed(42)
random.seed(42)

num_users = 1500
start_date = datetime(2026, 5, 1)
devices = ['Desktop', 'Mobile', 'Tablet']
channels = ['Organic Search', 'Paid Ads', 'Social Media', 'Direct', 'Email']

# Realistic conversion retention drops
funnel_stages = [
    ('homepage_view', 1.0),
    ('product_view', 0.70),
    ('add_to_cart', 0.40),
    ('checkout_initiate', 0.20),
    ('purchase_complete', 0.45)
]

data = []

for i in range(num_users):
    user_id = f"USR{10000 + i}"
    session_id = f"SES{50000 + i}"
    device = np.random.choice(devices, p=[0.4, 0.5, 0.1])
    channel = np.random.choice(channels, p=[0.3, 0.3, 0.2, 0.1, 0.1])
    
    session_time = start_date + timedelta(
        days=random.randint(0, 30),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59),
        seconds=random.randint(0, 59)
    )
    
    for stage_name, success_rate in funnel_stages:
        if random.random() <= success_rate:
            data.append({
                'session_id': session_id,
                'user_id': user_id,
                'timestamp': session_time.strftime('%Y-%m-%d %H:%M:%S'),
                'event_name': stage_name,
                'device_type': device,
                'traffic_channel': channel
            })
            session_time += timedelta(minutes=random.randint(1, 5), seconds=random.randint(0, 59))
        else:
            break

df = pd.DataFrame(data)
df.to_csv('ecommerce_funnel_data.csv', index=False)
print(f"🎉 Success! Dataset created with {len(df)} lines and saved to 'ecommerce_funnel_data.csv'.")