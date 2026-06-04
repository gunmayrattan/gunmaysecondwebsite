from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Michael Jackson - The King of Pop</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
        }

        /* Navigation */
        nav {
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            padding: 1rem 0;
            position: sticky;
            top: 0;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
            z-index: 100;
        }

        nav ul {
            list-style: none;
            display: flex;
            justify-content: center;
            gap: 2rem;
            flex-wrap: wrap;
        }

        nav a {
            color: white;
            text-decoration: none;
            font-weight: bold;
            transition: color 0.3s;
        }

        nav a:hover {
            color: #ffd700;
        }

        /* Header */
        header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 4rem 2rem;
            text-align: center;
        }

        header h1 {
            font-size: 3rem;
            margin-bottom: 0.5rem;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }

        header p {
            font-size: 1.5rem;
            font-style: italic;
        }

        /* Container */
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 2rem;
        }

        /* Sections */
        section {
            margin: 3rem 0;
            padding: 2rem;
            background: #f9f9f9;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }

        section h2 {
            color: #667eea;
            font-size: 2rem;
            margin-bottom: 1rem;
            border-bottom: 3px solid #764ba2;
            padding-bottom: 0.5rem;
        }

        section h3 {
            color: #764ba2;
            margin-top: 1.5rem;
            margin-bottom: 0.5rem;
        }

        /* Bio Section */
        .bio-container {
            display: flex;
            gap: 2rem;
            align-items: center;
            flex-wrap: wrap;
        }

        .bio-image {
            flex: 1;
            min-width: 300px;
        }

        .bio-image img {
            width: 100%;
            max-width: 400px;
            border-radius: 15px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }

        .bio-text {
            flex: 1;
            min-width: 300px;
        }

        /* Albums Grid */
        .albums-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
            margin: 2rem 0;
        }

        .album-card {
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
            transition: transform 0.3s, box-shadow 0.3s;
            padding: 1.5rem;
        }

        .album-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.2);
        }

        .album-card h3 {
            color: #667eea;
            margin-top: 0;
        }

        .album-year {
            color: #764ba2;
            font-weight: bold;
        }

        /* Achievements */
        .achievements {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem;
            margin: 2rem 0;
        }

        .achievement {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 2rem;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        }

        .achievement h3 {
            color: #ffd700;
            margin-top: 0;
        }

        /* Timeline */
        .timeline {
            position: relative;
            padding: 2rem 0;
        }

        .timeline-item {
            margin-bottom: 2rem;
            padding-left: 2rem;
            border-left: 3px solid #667eea;
            position: relative;
        }

        .timeline-item::before {
            content: '';
            position: absolute;
            left: -8px;
            top: 0;
            width: 13px;
            height: 13px;
            background: #764ba2;
            border-radius: 50%;
            border: 3px solid white;
        }

        .timeline-item h3 {
            margin-top: 0;
        }

        /* Gallery */
        .gallery {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin: 2rem 0;
        }

        .gallery-item {
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        }

        .gallery-item-content {
            padding: 1.5rem;
        }

        /* Footer */
        footer {
            background: #1a1a2e;
            color: white;
            text-align: center;
            padding: 2rem;
            margin-top: 3rem;
        }

        /* Responsive */
        @media (max-width: 768px) {
            header h1 {
                font-size: 2rem;
            }

            nav ul {
                gap: 1rem;
            }

            .bio-container {
                flex-direction: column;
            }
        }
    </style>
</head>
<body>
    <!-- Navigation -->
    <nav>
        <ul>
            <li><a href="#about">About</a></li>
            <li><a href="#albums">Albums</a></li>
            <li><a href="#achievements">Achievements</a></li>
            <li><a href="#timeline">Timeline</a></li>
            <li><a href="#legacy">Legacy</a></li>
        </ul>
    </nav>

    <!-- Header -->
    <header>
        <h1>🎤 Michael Jackson</h1>
        <p>The King of Pop</p>
    </header>

    <!-- Main Content -->
    <div class="container">
        <!-- About Section -->
        <section id="about">
            <h2>About Michael Jackson</h2>
            <div class="bio-container">
                <div class="bio-text">
                    <p>
                        Michael Joseph Jackson (August 29, 1958 – June 25, 2009) was an American singer, songwriter, and dancer. Dubbed the "King of Pop," he is recognized as one of the most influential cultural figures of the 20th century.
                    </p>
                    <h3>Early Life</h3>
                    <p>
                        Born in Gary, Indiana, Michael Jackson showed musical talent from a very young age. He rose to fame as the lead vocalist of the Jackson 5, one of the best-selling boy bands of all time. The group produced numerous hit songs and became a cultural phenomenon.
                    </p>
                    <h3>Solo Career</h3>
                    <p>
                        After leaving the Jackson 5, Michael embarked on a legendary solo career that spanned four decades. His distinctive musical style, innovative music videos, and groundbreaking performances revolutionized pop music and influenced countless artists.
                    </p>
                </div>
            </div>
        </section>

        <!-- Albums Section -->
        <section id="albums">
            <h2>Notable Albums</h2>
            <div class="albums-grid">
                <div class="album-card">
                    <h3>Thriller</h3>
                    <p class="album-year">1982</p>
                    <p>The best-selling album of all time with over 70 million copies sold worldwide. Features iconic tracks like "Billie Jean," "Beat It," and the title track "Thriller."</p>
                </div>
                <div class="album-card">
                    <h3>Bad</h3>
                    <p class="album-year">1987</p>
                    <p>A commercial and critical success featuring "Smooth Criminal," "The Way You Make Me Feel," and "Man in the Mirror."</p>
                </div>
                <div class="album-card">
                    <h3>Dangerous</h3>
                    <p class="album-year">1991</p>
                    <p>Showcases a darker, more mature sound with hits like "Black or White," "Remember the Time," and "In the Closet."</p>
                </div>
                <div class="album-card">
                    <h3>HIStory</h3>
                    <p class="album-year">1995</p>
                    <p>A double album featuring both new songs and greatest hits remixes, including "Earth Song" and "You Are Not Alone."</p>
                </div>
                <div class="album-card">
                    <h3>Off the Wall</h3>
                    <p class="album-year">1979</p>
                    <p>His first solo album, marking his transition from the Jackson 5 to a solo artist with incredible funk and soul influence.</p>
                </div>
                <div class="album-card">
                    <h3>Invincible</h3>
                    <p class="album-year">2001</p>
                    <p>His final studio album featuring "You Rock My World," "Butterflies," and various collaborations with top producers.</p>
                </div>
            </div>
        </section>

        <!-- Achievements Section -->
        <section id="achievements">
            <h2>Awards & Achievements</h2>
            <div class="achievements">
                <div class="achievement">
                    <h3>13 Grammy Awards</h3>
                    <p>One of the most awarded artists in Grammy history</p>
                </div>
                <div class="achievement">
                    <h3>26 American Music Awards</h3>
                    <p>Record for most AMAs won by an artist</p>
                </div>
                <div class="achievement">
                    <h3>39 Guinness World Records</h3>
                    <p>Holds numerous records in music and entertainment</p>
                </div>
                <div class="achievement">
                    <h3>Rock and Roll Hall of Fame</h3>
                    <p>Inducted twice - once with The Jackson 5 and as a solo artist</p>
                </div>
                <div class="achievement">
                    <h3>Songwriter of the Year</h3>
                    <p>Recognized for his songwriting contributions to popular music</p>
                </div>
                <div class="achievement">
                    <h3>MTV Video Music Awards</h3>
                    <p>Won 13 VMAs with iconic music videos</p>
                </div>
            </div>
        </section>

        <!-- Timeline Section -->
        <section id="timeline">
            <h2>Career Timeline</h2>
            <div class="timeline">
                <div class="timeline-item">
                    <h3>1964 - The Jackson 5 Begins</h3>
                    <p>Michael Jackson joins his brothers to form The Jackson 5, becoming an instant sensation.</p>
                </div>
                <div class="timeline-item">
                    <h3>1979 - Off the Wall</h3>
                    <p>Releases his first solo album, establishing himself as a solo artist with a fresh sound.</p>
                </div>
                <div class="timeline-item">
                    <h3>1982 - Thriller</h3>
                    <p>Releases the world's best-selling album of all time, changing pop music forever.</p>
                </div>
                <div class="timeline-item">
                    <h3>1983 - Billie Jean Performance</h3>
                    <p>Performs "Billie Jean" on the Motown 25 special, debuting the iconic moonwalk.</p>
                </div>
                <div class="timeline-item">
                    <h3>1987 - Bad Album</h3>
                    <p>Releases the Bad album, cementing his status as the King of Pop.</p>
                </div>
                <div class="timeline-item">
                    <h3>2009 - Final Concert Rehearsal</h3>
                    <p>Michael Jackson passes away on June 25, 2009, leaving behind an unparalleled legacy.</p>
                </div>
            </div>
        </section>

        <!-- Legacy Section -->
        <section id="legacy">
            <h2>Legacy</h2>
            <p>
                Michael Jackson's influence on music, dance, and popular culture is immeasurable. He broke racial barriers in the music industry, revolutionized music videos as an art form, and set new standards for live performances. His innovative dance moves, including the moonwalk and the robot, became iconic and are still emulated today.
            </p>
            <h3>Cultural Impact</h3>
            <p>
                Beyond music, Jackson was a philanthropist and humanitarian. He donated millions to various charities and was concerned with global issues including poverty, hunger, and environmental protection. His famous charity single "We Are the World," recorded with Lionel Richie, raised millions for famine relief in Africa.
            </p>
            <h3>Musical Innovation</h3>
            <p>
                Jackson's contributions to music production, songwriting, and performance have influenced generations of artists. His albums continue to be studied in music schools, and his songs remain timeless classics that resonate with audiences worldwide.
            </p>
        </section>
    </div>

    <!-- Footer -->
    <footer>
        <p>&copy; 2024 Michael Jackson Tribute Website | A celebration of the King of Pop's legacy</p>
    </footer>

    <script>
        // Smooth scrolling for navigation links
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth' });
                }
            });
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
