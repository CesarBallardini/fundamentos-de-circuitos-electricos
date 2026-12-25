function problema_de_practica_11_8()
  % Problema de práctica 11.8 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 470): senoide rectificada en onda completa.
  % Vrms² = (1/π)∫₀^π 64 sen²t dt = 32 V²; P = Vrms²/6 Ω; comprobación con la regla del trapecio.
  % Respuesta del libro: Vrms = 5.657 V, P = 5.334 W.
  Vm = 8; R = 6;                 % V, Ω
  Vrms = Vm / sqrt(2);
  t = linspace(0, pi, 200001);
  integral = trapz(t, (Vm * sin(t)).^2);
  printf('Vrms = %.6g V\n', Vrms);
  printf('P 6 Ω = %.6g W\n', Vrms^2 / R);
  printf('Vrms numérico = %.6g V\n', sqrt(integral / pi));
end
