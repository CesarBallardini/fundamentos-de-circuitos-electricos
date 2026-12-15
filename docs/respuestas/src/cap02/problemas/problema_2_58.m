function problema_2_58()
  % Problema 2.58 (Alexander y Sadiku, 3.ª ed., sección 2.8): la fuente que alimenta una lámpara a su tensión nominal.
  % LCK en el paralelo con la lámpara a 120 V; LTK en la malla (figura 2.122).
  i = 0.75 + 120 / 80;   % lámpara y resistor de 80 Ω, A
  printf('Vs = %.6g V\n', 120 + 40 * i);
end
