function problema_de_practica_4_4()
  % Problema de práctica 4.4 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 134): superposición con una fuente controlada.
  % LCK en el nodo x de la figura 4.11: (vx − E)/20 + vx/4 = I + 0.1vx, con cada fuente sola y con las dos.
  % Respuesta del libro: vx = 12.5 V.
  g = 1/20 + 1/4 - 0.1;   % la fuente controlada resta su ganancia de la conductancia del nodo
  printf('vx por 10 V = %.6g V\n', (10/20) / g);
  printf('vx por 2 A = %.6g V\n', 2 / g);
  printf('vx = %.6g V\n', (10/20 + 2) / g);
end
