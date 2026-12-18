function problema_12_84()
  % Problema 12.84 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): motor, capacitor y focos.
  % Motor: conj(S/3/Vfase); capacitor: conj(-j1800/Vab) de a a b; focos: conj(800/Vcn) de c al neutro.
  v = fasor(440 / sqrt(3), [0 -120 120]);     % Van, Vbn, Vcn
  s_motor = 4e3 * fasor(1, acos(0.72) * 180 / pi);
  im = conj(s_motor / 3 ./ v);                % corrientes del motor
  i_cap = conj(-1.8e3j / (v(1) - v(2)));      % de a hacia b por el capacitor
  i_luz = conj(800 / v(3));                   % de c al neutro por los focos
  imprimir_fasor('Ia', im(1) + i_cap, 'A');
  imprimir_fasor('Ib', im(2) - i_cap, 'A');
  imprimir_fasor('Ic', im(3) + i_luz, 'A');
  imprimir_fasor('In', -i_luz, 'A');
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo el módulo y el ángulo; una parte menor que 1e-9 del módulo es 0.
  x = [real(z), imag(z)];
  x(abs(x) <= 1e-9 * abs(z)) = 0;
  u = '';
  if ~isempty(unidad), u = [' ' unidad]; end
  ancho = sum(double(nombre) < 128 | double(nombre) >= 192);   % caracteres, no bytes (UTF-8)
  printf('%s = %.6g%+.6gj%s\n', nombre, x(1), x(2), u);
  printf('%s = %.6g%s ∠ %.6g°\n', blanks(ancho), abs(z), u, atan2(x(2), x(1)) * 180 / pi);
end
