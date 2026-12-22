function problema_de_practica_2_2()
  % Problema de práctica 2.2 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): tensión, conductancia y potencia.
  % Figura 2.9: 2 mA por un resistor de 10 kΩ; v = i R, G = 1/R, p = v i.
  % Respuesta del libro: v = 20 V, G = 100 μS, p = 40 mW.
  i = 2e-3; r = 10e3;   % A, Ω
  v = i * r;
  printf('v = %.6g V\n', v);
  printf('G = %.6g μS\n', 1 / r * 1e6);
  printf('p = %.6g mW\n', v * i * 1e3);
end
