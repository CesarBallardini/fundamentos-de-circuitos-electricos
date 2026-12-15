function problema_14_50()
  % Problema 14.50 (Alexander y Sadiku, 3.ª ed., sección 14.7): filtro RL con la salida en la bobina.
  % H = jωL/(R + jωL): H(0) = 0 y H(∞) = 1; ωc = R/L con R = 200 Ω y L = 0.1 H.
  R = 200;
  L = 0.1;
  printf('tipo = %s\n', 'pasaaltas');
  printf('fc = %.6g Hz\n', R / L / (2 * pi));
end
