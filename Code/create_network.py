#What needs to be imported
import pandas as pd
from Code.calculate_motif import calculate_motif_prob
from pyvis.network import Network

#Initiate a network ensuring that that the edges are directed and that the background color is black
net = Network(notebook='FALSE', height="100%", width="100%", 
              directed = True, bgcolor="#ad2524", font_color="white")

#The main data file
df = pd.read_csv('evita_motif.csv')

#The node's size is based on the number of times (irrespective of characters) it 
#appears in the musical. For easier scaling, we then normalize
motif_df = df['Motif'].value_counts(normalize = True).reset_index(name = "count")
motif_df.columns = ['Motif', 'count']  # Rename properly
motif_names = motif_df['Motif'].reset_index(drop=True)

###For each motif, which character sings it the most?
top_characters = df.groupby('Motif')['Character'].apply(lambda x: x.value_counts().idxmax()).reset_index()

#Merge motif_df and top_character
motif_df = pd.merge(motif_df , top_characters, how='inner', on='Motif')
motif_df.set_index('Motif')

motif_df['Character'] = motif_df['Character'].replace('Eva Peron', 'Eva_Peron')
motif_df['Character'] = motif_df['Character'].replace('Juan Peron', 'Juan_Peron')


# Each motif is given a node (which we then add to the network), we group it based on the character who sings it the most
for i in range(len(motif_names)):
    name = motif_names[i]
    net.add_node(
        name,
        label = name,
        size = motif_df.iloc[i]['count'] * 300, #Scale it up
        group = motif_df.iloc[i]['Character'],
        color = motif_df.iloc[i]['Character'],
        
    )


###This is the adjaency matrix that describe the connection between the nodes. 
adj_mat3 = calculate_motif_prob(df)

for source in adj_mat3.index:
    for target in adj_mat3.columns:
        weight = adj_mat3.loc[source, target]
        if weight != 0:
           net.add_edge(source, target, width=weight * 2, color='black') #scale it up


net.edges = [edge for edge in net.edges if edge['from'] != edge['to']]
net.barnes_hut(
    gravity=200,
    central_gravity=10,
    spring_length=50,
    spring_strength=0.05,
    damping=0.4,
    overlap =1
    
)




net.set_options("""
var options = {
  "nodes": {
    "font": { "color": "white" }
  },
  "groups": {
    
    "Chorus": { "color": { "background": "#BAA78C", "border": "#BAA78C" }, "borderWidth": 2 },
    "Che": { "color": { "background": "#13a564", "border": "#13a564" }, "borderWidth": 2 },
    "Migaldi": { "color": { "background": "#FFBDD3", "border": "#FFBDD3" }, "borderWidth": 2 },
    "Instrumental": { "color": { "background":"#e23e10", "border": "#e23e10" }, "borderWidth": 2 },
    "Juan_Peron": { "color": { "background": "#518ec7", "border": "#518ec7" }, "borderWidth": 2 },
    "Eva_Peron": { "color": { "background": "#f1bd52", "border": "black" }, "borderWidth": 2 }}
}
""")

net.show("network.html")



# Read HTML
with open("network.html", "r") as file:
    html = file.read()

style_tag =  """
<style>
  html, body {
    margin: 0;
    height: 100%;
    background-color: #ad2524;
    border: none;
  }
</style>"""


img_tag = '<img src="itsameevita.png" alt="Logo" style="position: fixed; bottom : 0px; right: 1vw; width: 25vw; height: auto; z-index: 1; style="transform: scaleX(-1);">'



# Your title HTML (outside script tag!)
title_html = """
<div style="
    position: absolute;
    top: 2vh;
    left: 0.5vw;
    z-index: 9999;
    color: white;
    padding: 1vh 1vw;
    border-radius: 0.5em;
    font-size: clamp(1.5rem, 5vw, 3.5rem);
    text-align: left;
    font-family: sans-serif;

">
   The musical motifs of Evita 
</div>
"""
paragraph_html = """
<div style="
        position: absolute;
    top: 12vh;
    left: 1w;
    z-index: 9999;
    color: white;
    padding: 1vh 2vw;
    border-radius: 8px;
    font-size: clamp(0.65rem, 1.2vw, 0.9rem);
    font-family: sans-serif;
    width: 90%;
    max-width: 55ch;
    line-height: 1.5;
    box-sizing: border-box;
">
<p>
<em>She had her moments—she had some style <br>
The best show in town was the crowd <br>
Outside the Casa Rosada crying "Eva Perón!" <br></em> <br> Chronicling the life of Eva Perón, Andrew Lloyd Webber's rock opera <em>Evita</em> premiered in 1976 to both critical and commercial acclaim. 
Here, I identify the different motifs that appear across the musical numbers. Sometimes, motifs can connect to other motifs like a chain. By using a directed network, the nodes represent the thirty identified motifs, and the
links represent the motifs that are connected. The size of each node indicates the number of times the motif would appear, while the edge connections reflect transitions between motifs with bolder lines indicating
greater transitions between the motifs. Clicking on the motif would play an example of the motif. This was created using Pyvis!
</p>
</div>
"""


# Your JavaScript code (no quotes around the HTML!)
js_code = """
<script>
  var audioMap = {
    'Requiem': new Audio('requiem.wav'),
    'Evita Main': new Audio('evita_main.wav'),
    'Che Sting': new Audio('chesting.wav'),
    'Exposition': new Audio('exposition.wav'),
    'Migaldi Serenade': new Audio('migaldiserenade.wav'),
    'I wanna be': new Audio('iwannabe.wav'),
    'Would I have done': new Audio('wouldihavedone.wav'),
    'Eva Rage': new Audio('evarage.wav'),
    'Warning': new Audio('warning.wav'),
    'Up and Down': new Audio('upanddown.wav'),
    'Bueno Aires': new Audio('buenoaires.wav'),
    'Justification': new Audio('justification.wav'),
    'Elites': new Audio('elites.wav'),
    'Elite sneering': new Audio('elite_sneering.wav'),
    'Lover’s lament': new Audio('loverslament.wav'),
    'Endorsement': new Audio('endorsement.wav'),
    'Peron Chant': new Audio('peronchant.wav'),
    'Peron Speech': new Audio('peronspeech.wav'),
    'Love': new Audio('love.wav'),
    'Dice Rolling': new Audio('dice_rolling.wav'),
    'Suitcase': new Audio('suitcase.wav'),
    'Shame': new Audio('shame.wav'),
    'New Argentina': new Audio('newargentina.wav'),
    'Peron Speech 2': new Audio('peronspeech2.wav'),
    'High Flying Adored': new Audio('highflyingadored.wav'),
    'Makeup': new Audio('makeup.wav'),
    'Actress': new Audio('actress.wav'),
    "Che's questioning": new Audio('questioning.wav'),
    'Waltz': new Audio('waltz.wav'),
    'Diamond': new Audio('diamond.wav')
  };

  network.on("click", function(params) {
    if (params.nodes.length > 0) {
      var clickedNode = params.nodes[0];

      // Stop all audios
      for (var key in audioMap) {
        if (audioMap.hasOwnProperty(key)) {
          audioMap[key].pause();
          audioMap[key].currentTime = 0;
        }
      }

      // Play the clicked node's audio (if it exists)
      if (audioMap.hasOwnProperty(clickedNode)) {
        audioMap[clickedNode].play();
      }
    }
  });
</script>
"""

# Inject the title and JS before </body>
html = html.replace("</body>", 
img_tag + title_html + js_code + paragraph_html + style_tag +"\n</body>")
# Save file
with open("network.html", "w") as file:
    file.write(html)
