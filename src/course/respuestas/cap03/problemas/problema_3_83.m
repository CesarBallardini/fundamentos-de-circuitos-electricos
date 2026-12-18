function problema_3_83()
  % Problema 3.83 (Alexander y Sadiku, 3.ª ed., sección 3.8): red dada por su lista de elementos.
  % LCK en el nodo 2 con la serie 70 Ω + 30 Ω.
  v2 = (20/20 - 2) / (1/20 + 1/50 + 1/(70 + 30));   % LCK en el nodo 2
  printf('red = %s\n', 'fuente de 20 V en el nodo 1; 20 Ω de 1 a 2; del nodo 2 a tierra: 50 Ω, la serie 70 Ω–30 Ω (por el nodo 3) y la fuente de 2 A');
  printf('v2 = %.6g V\n', v2);
end
