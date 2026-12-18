function problema_2_21()
  % Problema 2.21 (Alexander y Sadiku, 3.ª ed., sección 2.4): una fuente controlada por tensión en una malla.
  % LTK en la malla de la figura 2.85, con Vx = 5 i.
  i = 15 / (1 + 2 * 5 + 5 + 2);   % LTK: 15 = i + 2(5 i) + 5 i + 2 i
  printf('Vx = %.6g V\n', 5 * i);
end
