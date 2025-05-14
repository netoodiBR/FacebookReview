from google_play_scraper import Sort,reviews
import pandas as pd
import os
os.makedirs("../data/raw", exist_ok=True)


result, _ = reviews(
    'com.facebook.katana',
    lang='en',
    country='us',
    sort=Sort.NEWEST,
    count=1000
)

#converter para dataframe ( visual )
df = pd.DataFrame(result)
df= df[['content','score']] #texto(content)+nota(score)
df.to_csv('data/raw/reviews.csv',
          index=False)
