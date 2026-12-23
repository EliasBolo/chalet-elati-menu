export type Lang = "el" | "en";

export interface LocalizedText {
  el: string;
  en: string;
}

export interface MenuItem {
  name: LocalizedText;
  description?: LocalizedText;
  price: string;
}

export interface MenuSubcategory {
  id: string;
  title: LocalizedText;
  note?: LocalizedText;
  items: MenuItem[];
}

export interface MenuCategory {
  id: string;
  navLabel: LocalizedText;
  title: LocalizedText;
  subtitle?: LocalizedText;
  subcategories: MenuSubcategory[];
}

export const MENU_CATEGORIES: MenuCategory[] = [
  {
    id: "coffee-drinks",
    navLabel: { el: "Καφέδες & Ροφήματα", en: "Coffee & Drinks" },
    title: { el: "Καφέδες & Ροφήματα", en: "Coffee & Beverages" },
    subcategories: [
      {
        id: "coffees",
        title: { el: "Καφέδες", en: "Coffees" },
        items: [
          {
            name: { el: "Espresso / Double", en: "Espresso / Double" },
            price: "3,00€ / 4,50€",
          },
          {
            name: { el: "Cappuccino / Double", en: "Cappuccino / Double" },
            price: "4,50€ / 5,00€",
          },
          {
            name: {
              el: "Freddo Espresso / Cappuccino",
              en: "Freddo Espresso / Cappuccino",
            },
            price: "4,50€ / 5,00€",
          },
          {
            name: { el: "Φίλτρου Jacobs", en: "Filter Coffee Jacobs" },
            price: "4,00€",
          },
          {
            name: { el: "Nescafé / Φραπέ", en: "Nescafé / Frappé" },
            price: "4,00€ / 4,00€",
          },
        ],
      },
      {
        id: "hot-drinks",
        title: { el: "Ροφήματα", en: "Warm Beverages" },
        items: [
          {
            name: {
              el: "Σοκολάτα ζεστή / Vienna",
              en: "Hot Chocolate / Vienna",
            },
            price: "4,50€ / 5,00€",
          },
          {
            name: { el: "Σαλέπι", en: "Salep" },
            price: "6,00€",
          },
        ],
      },
      {
        id: "fresh-juices",
        title: { el: "Φρεσκοστιμμένοι Χυμοί", en: "Freshly Squeezed Juices" },
        items: [
          {
            name: { el: "Ρόδι", en: "Pomegranate" },
            price: "7,00€",
          },
          {
            name: { el: "Πορτοκάλι", en: "Orange" },
            price: "6,00€",
          },
        ],
      },
      {
        id: "tea-road",
        title: { el: "Ο Δρόμος του Τσαγιού", en: "The Road of Tea" },
        items: [
          {
            name: { el: "Ενέργειας", en: "Energy" },
            description: {
              el: "ιβίσκο, πορτοκάλι, κανέλα, ανανά, παπάγια, μαυρόροδο",
              en: "hibiscus, orange, cinnamon, pineapple, papaya, black rose",
            },
            price: "5,00€",
          },
          {
            name: { el: "Ευωδιαστό", en: "Aromatic" },
            description: {
              el: "πράσινο τσάι, κανέλα, ρόδο, κάρδαμο, πιπέρι, πορτοκάλι",
              en: "green tea, cinnamon, rose, cardamom, pepper, orange",
            },
            price: "5,00€",
          },
          {
            name: { el: "Καραμέλα", en: "Caramel" },
            description: {
              el: "μαύρο τσάι, ηλίανθο, καραμέλα",
              en: "black tea, sunflower, caramel",
            },
            price: "5,00€",
          },
          {
            name: { el: "Χριστουγεννιάτικο", en: "Christmas Blend" },
            description: {
              el: "μαύρο τσάι, γαρύφαλλο, κανέλα, πιπερόριζα, πορτοκάλι, αμύγδαλο",
              en: "black tea, clove, cinnamon, ginger, orange, almond",
            },
            price: "5,00€",
          },
          {
            name: { el: "Μάνγκο", en: "Mango" },
            description: {
              el: "πράσινο τσάι, τζίντζερ, γλυκόριζα, ανανά, πορτοκάλι, καρότο",
              en: "green tea, ginger, licorice, pineapple, orange, carrot",
            },
            price: "5,00€",
          },
        ],
      },
    ],
  },
  {
    id: "food",
    navLabel: { el: "Φαγητό", en: "Food" },
    title: { el: "Φαγητό", en: "Food" },
    subcategories: [
      {
        id: "soups",
        title: { el: "Σούπες", en: "Soups" },
        items: [
          {
            name: {
              el: "Κοτόσουπα με κρουτόν και λεμονάκι",
              en: "Chicken Soup with croutons & lemon",
            },
            price: "6,00€ / 9,00€",
          },
          {
            name: {
              el: "Τραχανάς με ντοματούλα",
              en: "Traditional Trahana with tomato",
            },
            price: "6,00€ / 9,00€",
          },
        ],
      },
      {
        id: "salads",
        title: { el: "Σαλάτες", en: "Salads" },
        items: [
          {
            name: { el: "Χωριάτικη", en: "Greek Village Salad" },
            description: {
              el: "αγγούρι, ντομάτα, ελιές, κρεμμύδι, πιπεριές, φέτα",
              en: "cucumber, tomato, olives, onion, peppers, feta cheese",
            },
            price: "12,00€",
          },
          {
            name: { el: "Πράσινη", en: "Green Salad" },
            description: {
              el: "ρόκα, σταμναγκάθι, iceberg, dressing βαλσάμικο, ντοματίνια",
              en: "arugula, stamnagathi greens, iceberg, balsamic dressing, cherry tomatoes",
            },
            price: "9,00€",
          },
          {
            name: { el: "Caprese", en: "Caprese" },
            description: {
              el: "πύργος ντομάτας και μοτσαρέλας και pesto βασιλικού",
              en: "tomato & mozzarella tower with basil pesto",
            },
            price: "10,00€",
          },
        ],
      },
      {
        id: "pasta",
        title: { el: "Pasta", en: "Pasta" },
        items: [
          {
            name: { el: "Βίδες Μπολονέζ", en: "Fusilli Bolognese" },
            price: "12,00€",
          },
          {
            name: { el: "Φαρφάλες Πέστο", en: "Farfalle Pesto" },
            price: "10,00€",
          },
          {
            name: { el: "Λιγκουίνι Napoliten", en: "Linguine Napoliten" },
            price: "8,00€",
          },
        ],
      },
      {
        id: "grill",
        title: { el: "Σχάρας", en: "From the Grill" },
        note: {
          el: "Όλα τα πιάτα συνοδεύονται από βραστή πατάτα με φρέσκο βούτυρο ή τηγανητές.",
          en: "All grill dishes are served with boiled potatoes with fresh butter or french fries.",
        },
        items: [
          {
            name: { el: "Κοτόπουλο φιλέτο", en: "Chicken Fillet" },
            price: "14,00€",
          },
          {
            name: { el: "Χοιρινό φιλέτο", en: "Pork Fillet" },
            price: "18,00€",
          },
          {
            name: { el: "Μοσχαρίσιο φιλέτο", en: "Beef Fillet" },
            price: "35,00€",
          },
        ],
      },
      {
        id: "snacks",
        title: { el: "Snacks", en: "Snacks" },
        items: [
          {
            name: { el: "Τοστ", en: "Toasted Sandwich" },
            price: "4,50€",
          },
          {
            name: { el: "Club Sandwich", en: "Club Sandwich" },
            price: "12,00€",
          },
          {
            name: { el: "Fondue Τυριών", en: "Cheese Fondue" },
            price: "26,00€",
          },
          {
            name: {
              el: "Pizza Margarita / Special",
              en: "Pizza Margarita / Special",
            },
            price: "12,00€ / 14,00€",
          },
          {
            name: {
              el: "Ποικιλία Αλλαντικών / Τυριών",
              en: "Charcuterie / Cheese Platter",
            },
            price: "8,00€ / 8,00€",
          },
        ],
      },
    ],
  },
  {
    id: "sweets",
    navLabel: { el: "Γλυκά", en: "Sweets" },
    title: { el: "Γλυκά", en: "Desserts" },
    subcategories: [
      {
        id: "desserts",
        title: { el: "Επιδόρπια", en: "Sweet Selections" },
        items: [
          {
            name: { el: "Πορτοκαλόπιτα", en: "Portokalopita (Orange Pie)" },
            price: "6,00€",
          },
          {
            name: { el: "Καρυδόπιτα", en: "Karydopita (Walnut Cake)" },
            price: "6,00€",
          },
          {
            name: { el: "Μηλόπιτα", en: "Apple Pie" },
            price: "6,00€",
          },
          {
            name: { el: "Κορμός Σοκολάτας", en: "Chocolate Mosaic Log" },
            price: "5,00€",
          },
          {
            name: { el: "Fondue Σοκολάτας", en: "Chocolate Fondue" },
            price: "18,00€",
          },
        ],
      },
    ],
  },
  {
    id: "wines-spirits",
    navLabel: { el: "Κρασιά & Ποτά", en: "Wine & Spirits" },
    title: { el: "Κρασιά & Ποτά", en: "Wine & Spirits" },
    subcategories: [
      {
        id: "by-the-glass",
        title: { el: "By the Glass", en: "By the Glass" },
        items: [
          {
            name: {
              el: "Ζεστό Χριστουγεννιάτικο Κρασί",
              en: "Mulled Christmas Wine",
            },
            price: "7,00€",
          },
          {
            name: {
              el: "Ποτήρι Κρασί Λευκό (Μοσχοφίλερο)",
              en: "Glass of White Wine (Moschofilero)",
            },
            price: "6,00€",
          },
          {
            name: {
              el: "Ποτήρι Κρασί Κόκκινο (Αγιωργίτικο)",
              en: "Glass of Red Wine (Agiorgitiko)",
            },
            price: "6,00€",
          },
          {
            name: { el: "Moscato d'Asti", en: "Moscato d'Asti" },
            price: "7,00€",
          },
          {
            name: { el: "Prosecco", en: "Prosecco" },
            price: "8,00€",
          },
        ],
      },
      {
        id: "wine-bottles",
        title: { el: "Φιάλες Κρασί", en: "Wine Bottles" },
        items: [
          {
            name: {
              el: "Τέσσερις Λίμνες Κυρ-Γιάννη",
              en: "Four Lakes Kir-Yianni",
            },
            description: {
              el: "Chardonnay - Gewürztraminer",
              en: "Chardonnay - Gewürztraminer",
            },
            price: "46,00€",
          },
          {
            name: { el: "La Tour Melas Idylle", en: "La Tour Melas Idylle" },
            price: "46,00€",
          },
          {
            name: { el: "Αγιωργίτικο Λαζαρίδη", en: "Agiorgitiko Lazaridi" },
            price: "68,00€",
          },
        ],
      },
      {
        id: "spirits",
        title: { el: "Αλκοολούχα", en: "Spirits & Cocktails" },
        items: [
          {
            name: { el: "Ποτά / Special", en: "Spirits / Premium" },
            price: "9,00€ / 12,00€",
          },
          {
            name: { el: "Cocktail", en: "Cocktail" },
            price: "12,00€",
          },
          {
            name: { el: "Σφηνάκι", en: "Shot" },
            price: "4,00€",
          },
        ],
      },
    ],
  },
];
