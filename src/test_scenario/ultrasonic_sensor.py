#!/usr/bin/env python3
"""
Scénario de test : Sécurisation des données d'un capteur ultrason
pour application automobile
"""

import struct
import time
from typing import bytes, Dict, Any


class UltrasonicSensorScenario:
    """
    Simule le scénario de sécurisation des données d'un capteur ultrason
    dans un contexte automobile (bus CAN/LIN/SENT)
    """
    
    def __init__(self):
        self.sensor_id = 0x01  # ID du capteur
        self.frame_counter = 0
    
    def generate_sensor_frame(self, distance: float = None) -> bytes:
        """
        Génère une trame de capteur ultrason simulée
        
        Format de la trame:
        - Sensor ID: 1 byte
        - Timestamp/Counter: 4 bytes
        - Distance: 4 bytes (float)
        - Status flags: 1 byte
        
        Total: 10 bytes (taille typique pour une trame CAN)
        
        Args:
            distance: Distance mesurée en cm (None = valeur aléatoire)
            
        Returns:
            Trame de données en bytes
        """
        if distance is None:
            # Simuler une distance entre 10 cm et 500 cm
            import random
            distance = random.uniform(10.0, 500.0)
        
        self.frame_counter += 1
        timestamp = int(time.time() * 1000) % (2**32)  # Timestamp en ms (32 bits)
        
        # Construire la trame
        frame = struct.pack(
            '!B I f B',  # Format: byte, unsigned int, float, byte
            self.sensor_id,
            timestamp,
            distance,
            0x00  # Status flags (0 = OK)
        )
        
        return frame
    
    def parse_sensor_frame(self, frame: bytes) -> Dict[str, Any]:
        """
        Parse une trame de capteur
        
        Args:
            frame: Trame de données en bytes
            
        Returns:
            Dictionnaire avec les données parsées
        """
        if len(frame) < 10:
            raise ValueError("Trame trop courte")
        
        sensor_id, timestamp, distance, status = struct.unpack('!B I f B', frame[:10])
        
        return {
            'sensor_id': sensor_id,
            'timestamp': timestamp,
            'distance': distance,
            'status': status,
            'raw': frame
        }
    
    def generate_test_dataset(self, num_frames: int = 1000) -> list:
        """
        Génère un dataset de test avec plusieurs trames
        
        Args:
            num_frames: Nombre de trames à générer
            
        Returns:
            Liste de trames (bytes)
        """
        frames = []
        for _ in range(num_frames):
            frames.append(self.generate_sensor_frame())
        return frames
    
    def simulate_attack(self, frame: bytes, attack_type: str = "modification") -> bytes:
        """
        Simule une attaque sur la trame (pour tester l'intégrité)
        
        Args:
            frame: Trame originale
            attack_type: Type d'attaque ("modification", "replay", "injection")
            
        Returns:
            Trame modifiée
        """
        if attack_type == "modification":
            # Modifier la distance (attaque par manipulation)
            parsed = self.parse_sensor_frame(frame)
            # Modifier la distance pour simuler un faux obstacle
            fake_distance = 0.0  # Distance critique (obstacle très proche)
            modified_frame = struct.pack(
                '!B I f B',
                parsed['sensor_id'],
                parsed['timestamp'],
                fake_distance,
                parsed['status']
            )
            return modified_frame
        elif attack_type == "replay":
            # Replay attack: réutiliser une ancienne trame
            return frame
        else:
            return frame


if __name__ == "__main__":
    # Test du scénario
    scenario = UltrasonicSensorScenario()
    
    # Générer une trame
    frame = scenario.generate_sensor_frame(distance=150.5)
    print(f"Trame générée: {frame.hex()}")
    print(f"Taille: {len(frame)} bytes")
    
    # Parser la trame
    parsed = scenario.parse_sensor_frame(frame)
    print(f"\nDonnées parsées:")
    for key, value in parsed.items():
        if key != 'raw':
            print(f"  {key}: {value}")
    
    # Générer un dataset
    dataset = scenario.generate_test_dataset(10)
    print(f"\nDataset généré: {len(dataset)} trames")

