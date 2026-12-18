function problema_11_75()
  % Problema 11.75 (Alexander y Sadiku, 3.ª ed., sección 11.8): potencia de tres cargas en paralelo.
  % S = Σ Vrms²/Z*; fp = P/|S|.
  Z = [80 - 50i, 120 + 70i, 60];   % Ω
  S = sum(240^2 ./ conj(Z));
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) S = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('b) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end
