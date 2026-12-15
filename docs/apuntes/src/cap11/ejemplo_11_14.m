function ejemplo_11_14()
  % Ejemplo 11.14 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 480): potencia compleja de dos cargas en paralelo.
  % Sk = |V|²/Zk*; S = S1 + S2; fp = P/|S|.
  % Respuesta del libro: S1 = 207.85 − j120 VA, S2 = 254.6 + j254.6 VA, S = 462.4 + j134.6 VA, |S| = 481.6 VA, fp =
  % 0.96 atrasado.
  V = 120 * exp(1i * deg2rad(10));    % V rms
  Z1 = 60 * exp(-1i * deg2rad(30));   % Ω
  Z2 = 40 * exp(1i * deg2rad(45));    % Ω
  S1 = abs(V)^2 / conj(Z1);
  S2 = abs(V)^2 / conj(Z2);
  S = S1 + S2;
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('S1 = %.6g%+.6gj VA\n', real(S1), imag(S1));
  printf('S2 = %.6g%+.6gj VA\n', real(S2), imag(S2));
  printf('S total = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('|S| = %.6g VA\n', abs(S));
  printf('fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end
