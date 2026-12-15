function problema_2_16()
  % Problema 2.16 (Alexander y Sadiku, 3.ª ed., sección 2.4): una malla con dos fuentes.
  % LTK en la única malla de la figura 2.80; Vo = 9 - 6 i.
  i = (9 - 3) / (6 + 2);   % corriente de la malla, A
  printf('Vo = %.6g V\n', 9 - 6 * i);
end
