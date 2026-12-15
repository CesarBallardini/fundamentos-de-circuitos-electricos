function problema_11_38()
  % Problema 11.38 (Alexander y Sadiku, 3.ª ed., sección 11.5): potencia de tres cargas en paralelo.
  % S = suma de Vrms²/Z* de cada rama; fp = P/|S|.
  Vrms = 220;                         % V
  Z = [124, 20 - 25i, 90 + 80i];      % Ω
  S = sum(Vrms^2 ./ conj(Z));
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) P = %.6g W\n', real(S));
  printf('b) Q = %.6g VAR\n', imag(S));
  printf('c) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end
