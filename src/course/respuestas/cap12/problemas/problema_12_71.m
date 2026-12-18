function problema_12_71()
  % Problema 12.71 (Alexander y Sadiku, 3.ª ed., sección 12.10): delta desbalanceada medida con dos wattímetros.
  % IAB = Vab/ZAB...; Ia = IAB - ICA, Ic = ICA - IBC; W1 = Re(Vab conj(Ia)), W2 = Re(Vcb conj(Ic)).
  vl = fasor(208, [0 -120 120]);              % Vab, Vbc, Vca
  ifase = vl ./ [20, 10 - 10j, 12 + 5j];
  ia = ifase(1) - ifase(3); ic = ifase(3) - ifase(2);
  s = sum(vl .* conj(ifase));
  printf('a) W1 = %.6g W\n', real(vl(1) * conj(ia)));
  printf('a) W2 = %.6g W\n', real(-vl(2) * conj(ic)));
  printf('b) |S| = %.6g VA\n', abs(s));
  imprimir_fasor('S', s, 'VA');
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
