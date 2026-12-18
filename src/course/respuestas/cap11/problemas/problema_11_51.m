function problema_11_51()
  % Problema 11.51 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencias que entrega una fuente.
  % Z = 2 + (10 − j5) || (8 + j6); S = Vs I* (eficaz) o ½Vs I* (pico).
  Vs = 16 * exp(1i * deg2rad(45));   % V
  Z1 = 10 - 5i; Z2 = 8 + 6i;         % Ω
  Z = 2 + Z1 * Z2 / (Z1 + Z2);
  S = Vs * conj(Vs / Z);             % fasor eficaz
  pico = 0.5 * S;                    % fasor de pico
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('a) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('b) P = %.6g W\n', real(S));
  printf('c) Q = %.6g VAR\n', imag(S));
  printf('d) |S| = %.6g VA\n', abs(S));
  printf('e) S = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('con fasor de pico: b) P = %.6g W\n', real(pico));
  printf('con fasor de pico: c) Q = %.6g VAR\n', imag(pico));
  printf('con fasor de pico: d) |S| = %.6g VA\n', abs(pico));
  printf('con fasor de pico: e) S = %.6g%+.6gj VA\n', real(pico), imag(pico));
end
