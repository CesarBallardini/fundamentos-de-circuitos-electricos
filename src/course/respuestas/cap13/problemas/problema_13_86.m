function problema_13_86()
  % Problema 13.86 (Alexander y Sadiku, 3.ª ed., sección 13.9): impedancia reflejada de una carga de 3 Ω.
  % Z = ZL/n^2.
  n = 48 / 2400;
  printf('Z reflejada = %.6g Ω\n', 3 / n^2);
end
