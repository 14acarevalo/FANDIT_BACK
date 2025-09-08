# zoo_api/serializers.py

from rest_framework import serializers
from .models import Zoo, AnimalSpecies
from collections import defaultdict

class AnimalSpeciesSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnimalSpecies
        fields = ['nombre_vulgar', 'nombre_cientifico', 'familia', 'en_peligro_extincion']

class ZooCreateUpdateSerializer(serializers.ModelSerializer):
    # Campo personalizado para recibir una lista de nombres científicos pedidos
    animales = serializers.ListField(
        child=serializers.CharField(max_length=255),
        write_only=True,
        required=True,
        help_text="Lista de nombres científicos de las especies animales a asociar."
    )

    class Meta:
        model = Zoo
        fields = ['id', 'nombre', 'ciudad', 'pais', 'tamaño_m2', 'presupuesto_anual', 'animales']

    def create(self, validated_data):
        nombres_cientificos = validated_data.pop('animales')
        zoo = Zoo.objects.create(**validated_data)
        for nombre in nombres_cientificos:
            # Busca la especie por nombre_cientifico. Si no existe, la crea (para evitar errores).
            especie, created = AnimalSpecies.objects.get_or_create(nombre_cientifico=nombre)
            zoo.animales.add(especie)
        return zoo

    def update(self, instance, validated_data):
        nombres_cientificos = validated_data.pop('animales', None)
        # Actualiza los campos del zoo
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if nombres_cientificos is not None:
            instance.animales.clear()
            for nombre in nombres_cientificos:
                especie, created = AnimalSpecies.objects.get_or_create(nombre_cientifico=nombre)
                instance.animales.add(especie)

        return instance

class ZooListSerializer(serializers.ModelSerializer):
    total_animales = serializers.SerializerMethodField()
    animales_por_familia = serializers.SerializerMethodField()

    class Meta:
        model = Zoo
        fields = ['id', 'nombre', 'ciudad', 'pais', 'tamaño_m2', 'presupuesto_anual', 'total_animales', 'animales_por_familia']

    def get_total_animales(self, obj):
        return obj.animales.count()

    def get_animales_por_familia(self, obj):
        # Agrupa los nombres vulgares de los animales por su familia.
        agrupados = defaultdict(list)
        for animal in obj.animales.all():
            agrupados[animal.familia].append(animal.nombre_vulgar)
        return dict(agrupados)