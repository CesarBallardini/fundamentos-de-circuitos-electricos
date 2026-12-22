function problema_de_practica_7_9()
  % Problema de práctica 7.9 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 273): integrales con impulsos.
  % a) ∫(t³ + 5t² + 10)δ(t + 3) dt sobre toda la recta; b) ∫ de 0 a 10 de δ(t − π)cos 3t dt.
  % Respuesta del libro: 28, −1.
  a = (-3)^3 + 5 * (-3)^2 + 10;
  b = cos(3 * pi);
  ancho = 1e-3;   % pulso gaussiano de área 1 en lugar del impulso
  pulso = @(t) exp(-0.5 * (t / ancho).^2) / (ancho * sqrt(2 * pi));
  t = linspace(-4, -2, 20001);
  a_pulso = trapz(t, (t.^3 + 5 * t.^2 + 10) .* pulso(t + 3));
  t = linspace(0, 10, 100001);
  b_pulso = trapz(t, pulso(t - pi) .* cos(3 * t));
  printf('a) = %.6g\n', a);
  printf('b) = %.6g\n', b);
  printf('a) con un pulso angosto = %.6g\n', a_pulso);
  printf('b) con un pulso angosto = %.6g\n', b_pulso);
end
