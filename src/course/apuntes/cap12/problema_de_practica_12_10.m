function problema_de_practica_12_10()
  % Problema de práctica 12.10 (Alexander y Sadiku, 3.ª ed., sección 12.8, p. 528): un Δ-Δ desbalanceado.
  % IAB = Vab/(−j5), IBC = Vbc/(j10), IAC = Vac/10; Ia = IAB + IAC, Ib = IBC − IAB, Ic = −IAC − IBC.
  % Respuesta del libro: 64∠80.1°, 38.1∠−60°, 42.5∠225° A; 4.84 kW.
  vab = fasor(220, 0); vbc = fasor(220, 120); vca = fasor(220, -120);
  iab = vab / -5j; ibc = vbc / 10j; iac = -vca / 10;
  imprimir_fasor('Ia', iab + iac, 'A');
  imprimir_fasor('Ib', ibc - iab, 'A');
  imprimir_fasor('Ic', -iac - ibc, 'A');
  printf('P = %.6g W\n', abs(iac)^2 * 10);
  imprimir_fasor('S carga', vab * conj(iab) + vbc * conj(ibc) - vca * conj(iac), 'VA');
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
