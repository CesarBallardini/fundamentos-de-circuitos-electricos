function problema_16_56()
  % Problema 16.56 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un pasabanda de segundo orden.
  R = 1e3;                 % elegido
  Cap = 1 / (2 * R);       % 1/(RC) = 2
  L = 1 / (6 * Cap);       % 1/(LC) = 6
  printf('L = %.6g H\n', L);
  printf('C = %.6g µF\n', Cap * 1e6);
end
