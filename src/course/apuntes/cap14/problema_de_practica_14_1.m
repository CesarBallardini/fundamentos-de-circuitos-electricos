function problema_de_practica_14_1()
  % Problema de práctica 14.1 (Alexander y Sadiku, 3.ª ed., sección 14.2, p. 616): un pasaaltas RL.
  % H = jωL/(R + jωL) = (jω/ω0)/(1 + jω/ω0), con ω0 = R/L (figura 14.4).
  % Respuesta del libro: H = jωL/(R + jωL); en ω0, H = 0.707 y φ = 45° (figura 14.5).
  h = @(x) 1i * x ./ (1 + 1i * x);
  printf('H en ω0 = %.6g\n', abs(h(1)));
  printf('φ en ω0 = %.6g °\n', angle(h(1)) * 180 / pi);
  printf('H en 10ω0 = %.6g\n', abs(h(10)));
  printf('φ en 10ω0 = %.6g °\n', angle(h(10)) * 180 / pi);
end
