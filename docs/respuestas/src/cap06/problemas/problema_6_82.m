function problema_6_82()
  % Problema 6.82 (Alexander y Sadiku, 3.ª ed., sección 6.6): amplificador con un término integral.
  % No inversor con Rf + 1/(sC) de realimentación: 1 + Rf/Ri = 10 y 1/(Ri C) = 2, con Ri = 100 kOhm.
  Ri = 100e3;   % Ohm
  printf('Ri = %.6g kΩ\n', Ri / 1e3);
  printf('Rf = %.6g kΩ\n', (10 - 1) * Ri / 1e3);
  printf('C = %.6g µF\n', 1 / (2 * Ri) * 1e6);
end
