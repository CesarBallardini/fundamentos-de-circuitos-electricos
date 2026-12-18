function problema_11_47()
  % Problema 11.47 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja de cuatro cargas.
  % a) y b) S = ½V I* (pico); c) S = Vrms²/Z*; d) S = Irms² Z.
  fasor = @(m, a) m * exp(1i * deg2rad(a));
  S = [0.5 * fasor(112, 10) * conj(fasor(4, -50)), ...
       0.5 * 160 * conj(fasor(4, 45)), ...
       80^2 / conj(fasor(50, 30)), ...
       10^2 * fasor(100, 45)];
  partes = 'abcd';
  for k = 1:4
    printf('%s) S = %.6g%+.6gj VA\n', partes(k), real(S(k)), imag(S(k)));
    printf('%s) P = %.6g W\n', partes(k), real(S(k)));
    printf('%s) Q = %.6g VAR\n', partes(k), imag(S(k)));
  end
end
