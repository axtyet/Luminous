let obj = JSON.parse($response.body);
obj.data.objects.forEach(item => {
  item.imageUrl = "https://raw.githubusercontent.com/axtyet/Luminous/main/upstream/wool_scripts/pic/rewrite/warm_water.png";
});
$done({body: JSON.stringify(obj)});
