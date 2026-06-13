# E-commerce Funnel Evaluation & Drop-off Analysis

An end-to-end data analytics project that simulates user journeys on a retail platform, processes the tracking logs in a relational database, and visualizes conversion drops at each stage of the checkout funnel.

## 🚀 Key Accomplishments & Tech Skills Demonstrated
- **Synthetic Data Engineering:** Deployed a Python script utilizing `pandas` and `numpy` to generate 1,500 realistic user session logs tracking structured sequential events based on realistic e-commerce retention behaviors.
- **Relational Database Design:** Created a dedicated schema and analytical data tables inside MySQL Server with appropriate tracking constraints (`session_id`, `user_id`, `timestamp`, `event_name`, etc.).
- **Analytical Problem Solving:** Authored and executed 10 core industry-standard SQL queries tracking traffic volume, user distribution across channels, high-priority cart abandoners, and time-to-convert session aggregates.
- **Data Visualization:** Built an automated Python visualization script using `matplotlib` and `seaborn` to render a clean, presentation-ready funnel chart showing exact session volumes and conversion drop percentages.

## 🛠️ Project Structure & Tech Stack
- **Database Engine:** MySQL Server & MySQL Workbench
- **Languages:** Python 3.14, SQL
- **Libraries Used:** Pandas, NumPy, Matplotlib, Seaborn
- **Version Control:** Git & GitHub

## 📊 Visual Funnel Output
The automated pipeline outputs a visual chart tracking user progression:
- "ecommerce_funnel_chart.png" (Visualizes unique session volumes and percentage progression from the homepage down to the final purchase).
