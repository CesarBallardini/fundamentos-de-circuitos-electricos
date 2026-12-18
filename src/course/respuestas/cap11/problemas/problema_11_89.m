function problema_11_89()
  % Problema 11.89 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia e impedancia de un calefactor.
  % S = 12 kVA∠acos(0.78); Z = Vrms²/S*.
  S = 12e3 * exp(1i * acos(0.78));   % atrasado: Q > 0
  printf('a) |S| = %.6g VA\n', abs(S));
  printf('a) S = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('b) Z = %.6g%+.6gj Ω\n', real(210^2 / conj(S)), imag(210^2 / conj(S)));
end
