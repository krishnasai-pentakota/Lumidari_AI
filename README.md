# Lumidari

Website for Lumidari, an agency for local businesses in Visakhapatnam, run by a group of 10 people and 10 freelancers.

**Live (GitHub Pages, until the domain is set up):** https://krishnasai-pentakota.github.io/Lumidari_AI/

## Pages

| Page | What it shows |
| --- | --- |
| `index.html` | Home: our two recent builds, who we help, how it connects, automated replies, team, how we work |
| `timbertrack.html` | TimberTrack for Aditya Traders: before and after, Loads App and Mills App videos, finish-a-load demo, architecture |
| `clinic.html` | Sri Ratna's Homoeo Clinic: website, booking, dashboard, TV, banner, the WhatsApp assistant, architecture |
| `hotels.html`, `restaurants.html`, `optical.html`, `dental.html`, `stores.html` | One page per business type: problems, a WhatsApp chat to try, how it connects, before and after, enquiry |
| `promotion.html` | Digital promotion and ads (coming soon) |
| `whatsapp-replies.html` | How automated WhatsApp replies work, and the three levels |
| `audit.html` | Free business audit form that opens a ready WhatsApp message |

Every enquiry button opens WhatsApp to +91 63050 51175 with a message based on the business type and the problem chosen.

## Editing

The pages are generated. Change the text in `src/content.py` (businesses, problems, chats) or the layouts in `src/templates/`, styles in `src/assets/`, then run:

```
pip install jinja2
python3 src/build.py
```

This rewrites the `.html` files and `assets/site.css`, `assets/site.js`. Animations use [anime.js](https://animejs.com) (MIT), kept in `assets/vendor/`.

To add a client review, put the owner's approved words in `REVIEWS` in `src/content.py` and rebuild.

To view locally, run `python3 -m http.server` in this folder and open http://localhost:8000.

All screens, videos and chats use sample customers and figures. No real customer data is in this repository.

## Moving to your own domain

Add a `CNAME` file with the domain, point the domain's DNS to GitHub Pages, and update `SITE_URL` in `src/content.py`. All links between pages are relative, so nothing else changes.

## Contact

Krishna Sai Pentakota · WhatsApp +91 63050 51175 · pentakotakrishnasai17@gmail.com
