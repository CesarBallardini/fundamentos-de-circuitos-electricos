function ejemplo_6_13()
  % Ejemplo 6.13 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 235): un integrador sumador.
  % Figura 6.36: vo = -(1/R1C) int v1 - (1/R2C) int v2, con v1 = 10 cos 2t mV y v2 = 0.5 t mV.
  % Respuesta del libro: vo = −0.833 sen 2t − 1.25t² mV.
  R1 = 3e6; R2 = 100e3; C = 2e-6;   % Ohm, Ohm, F
  a = (1 / (R1 * C)) * 10 / 2;      % mV, coeficiente de sen 2t
  b = (1 / (R2 * C)) * 0.5 / 2;     % mV/s^2, coeficiente de t^2
  printf('vo(t) = %s mV\n', sprintf('$-%.3g\\sin 2t-%.3gt^2$', a, b));
  printf('vo(1 s) = %.6g mV\n', -a * sin(2) - b * 1^2);
end
