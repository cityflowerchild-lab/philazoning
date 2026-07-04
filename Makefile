all: philadelphia

.PHONY: all clean philadelphia

clean:
	rm -rf generated/*

clean_maps:
	find . | grep density_map | xargs rm

philadelphia: generated/philadelphia/density_map.geojson

generated/philadelphia/density_map.geojson:
	ENV/bin/python ./lib/philadelphia/map.py
