function problema_11_42()
  % Problema 11.42 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia, corriente e impedancia de una carga.
  % S = |S|∠acos(fp); Irms = |S|/Vrms; Z = Vrms²/S*; L = X/ω.
  S_modulo = 120; fp = 0.707; Vrms = 110; omega = 2 * pi * 60;
  S = S_modulo * exp(1i * acos(fp));   % atrasado: Q > 0
  Z = Vrms^2 / conj(S);
  printf('a) S = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('b) Irms = %.6g A\n', abs(S) / Vrms);
  printf('c) Z = %.6g%+.6gj Ω\n', real(Z), imag(Z));
  printf('d) R = %.6g Ω\n', real(Z));
  printf('d) L = %.6g H\n', imag(Z) / omega);
end
