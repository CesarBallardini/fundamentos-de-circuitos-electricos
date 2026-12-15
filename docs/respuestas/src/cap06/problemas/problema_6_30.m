function problema_6_30()
  % Problema 6.30 (Alexander y Sadiku, 3.ª ed., sección 6.3): tensión de un capacitor con corriente triangular.
  % Figura 6.62: vo = (1/3 µF) int is por tramos (la serie lleva la corriente de la fuente).
  a = 60e-3 / 3e-6 / 2 / 1e3;   % kV/s^2, coeficiente de t^2 en el primer tramo
  printf('vo(t) = %s kV\n', sprintf('$%gt^2$ en 0 < t < 1 s; $%g(4t-t^2-2)$ en 1 < t < 2 s; %g en t > 2 s', a, a, 2 * a));
end
