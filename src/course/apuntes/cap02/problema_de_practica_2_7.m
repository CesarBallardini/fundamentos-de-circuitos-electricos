function problema_de_practica_2_7()
  % Problema de práctica 2.7 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 42): LCK con una fuente controlada.
  % Figura 2.26: 6 = vo/2 + (vo/2)/4 + vo/8 en el nodo superior; io = vo/2.
  % Respuesta del libro: vo = 8 V, io = 4 A.
  vo = 6 / (1/2 + 1/8 + 1/8);   % V
  printf('vo = %.6g V\n', vo);
  printf('io = %.6g A\n', vo / 2);
end
