function problema_1_20()
  % Problema 1.20 (Alexander y Sadiku, 3.ª ed., sección 1.6): tensión Vo.
  % Figura 1.31: LTK en la malla izquierda, 30 = 12 + Vo; V(C) = -5 Io (el - de la fuente está en C).
  Io = 2;   % A
  printf('Vo = %.6g V\n', 30 - 12);
  printf('V(C) = %.6g V\n', -5 * Io);
end
