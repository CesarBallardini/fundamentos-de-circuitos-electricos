function problema_6_70()
  % Problema 6.70 (Alexander y Sadiku, 3.ª ed., sección 6.6): diseño de un integrador.
  % Integrador inversor con 1/RC = 50 1/s y R = 100 kOhm.
  R = 100e3;             % Ohm
  C = 1 / (50 * R);      % F
  printf('R = %.6g kΩ\n', R / 1e3);
  printf('C = %.6g µF\n', C * 1e6);
end
