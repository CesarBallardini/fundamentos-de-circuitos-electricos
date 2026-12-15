function problema_13_87()
  % Problema 13.87 (Alexander y Sadiku, 3.ª ed., sección 13.9): acoplamiento de una antena a un receptor.
  % 300/n^2 = 75; la relación inversa es 1/n.
  n = sqrt(300 / 75);   % 300/n^2 = 75
  printf('n = %.6g\n', n);
  printf('con n = N1/N2: n = %.6g\n', 1 / n);
end
