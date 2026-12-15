function ejemplo_14_1()
  % Ejemplo 14.1 (Alexander y Sadiku, 3.ª ed., sección 14.2, pp. 615–616): respuesta en frecuencia de un pasabajas RC.
  % H = 1/(1 + jωRC) = 1/(1 + jω/ω0): depende sólo de x = ω/ω0 (figura 14.2, tabla 14.1).
  % Respuesta del libro: en ω0, H = 0.71 y φ = −45°; en 10ω0, H = 0.1 y φ = −84°.
  h = @(x) 1 ./ (1 + 1i * x);
  printf('H en ω0 = %.6g\n', abs(h(1)));
  printf('φ en ω0 = %.6g °\n', angle(h(1)) * 180 / pi);
  printf('H en 10ω0 = %.6g\n', abs(h(10)));
  printf('φ en 10ω0 = %.6g °\n', angle(h(10)) * 180 / pi);
end
