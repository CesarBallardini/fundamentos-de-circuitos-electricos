function problema_15_27()
  % Problema 15.27 (Alexander y Sadiku, 3.ª ed., sección 15.4): inversas con polos reales, una impropia y un polo doble.
  % Respuesta literal (texto), valor en un instante con los residuos de residue, y los polos y residuos.
  % a) f(t): un término (numerador, denominador, retardo) por fila.
  f_a = {[3 1], conv([1 0], [1 1]), 0};
  % b) f(t): un término (numerador, denominador, retardo) por fila.
  f_b = {[3 1], [1 4], 0};
  % c) f(t): un término (numerador, denominador, retardo) por fila.
  f_c = {[4], conv([1 1], [1 3]), 0};
  % d) f(t): un término (numerador, denominador, retardo) por fila.
  f_d = {[12], conv([1 2], conv([1 2], [1 4])), 0};
  printf('a) f(t) = %s\n', '$1 + 2e^{-t}$');
  printf('a) f(1) = %s\n', numeros(valor(f_a, 1.0)));
  printf('b) f(t) = %s\n', '$3\delta(t) - 11e^{-4t}$');
  printf('b) f(1) = %s\n', numeros(valor(f_b, 1.0)));
  printf('c) f(t) = %s\n', '$2e^{-t} - 2e^{-3t}$');
  printf('c) f(1) = %s\n', numeros(valor(f_c, 1.0)));
  printf('d) f(t) = %s\n', '$-3e^{-2t} + 6te^{-2t} + 3e^{-4t}$');
  printf('d) f(1) = %s\n', numeros(valor(f_d, 1.0)));
  incisos = {'a', f_a; 'b', f_b; 'c', f_c; 'd', f_d};
  for i = 1:size(incisos, 1)
    [inciso, terminos] = incisos{i, :};
    for j = 1:size(terminos, 1)
      cual = '';
      if ~isempty(inciso), cual = [inciso ') ']; end
      if size(terminos, 1) > 1, cual = sprintf('%stérmino %d: ', cual, j); end
      [r, p, e, k] = fracciones(terminos{j, 1}, terminos{j, 2});
      printf('%spolos = %s\n', cual, numeros(p));
      printf('%sresiduos = %s\n', cual, numeros(r));
      if max(e) > 1, printf('%spotencias de los términos r/(s − p)^k = %s\n', cual, numeros(e)); end
      if ~isempty(k), printf('%sparte entera = %s\n', cual, numeros(k)); end
    end
  end
end

function [r, p, e, k] = fracciones(num, den)
  % Residuos r, polos p, potencia e de cada término r/(s - p)^e y parte entera k de num/den (residue),
  % ordenados por polo (parte real y después imaginaria, de menor a mayor) y potencia, como en Python.
  [r, p, k, e] = residue(num, den);
  [~, orden] = sortrows([round(real(p) * 1e9), round(imag(p) * 1e9), e]);
  r = r(orden);
  p = p(orden);
  e = e(orden);
end

function f = inversa(r, p, e, t)
  % Parte regular de la inversa en t >= 0: suma de r t^(e-1)/(e-1)! e^(pt), las fracciones término a término.
  terminos = r .* t .^ (e - 1) ./ factorial(e - 1) .* exp(p * t);
  f = real(sum(terminos));
  if abs(f) < 1e-9 * sum(abs(terminos))   % residuo de redondeo de una suma que se anula: va a cero
    f = 0;
  end
end

function f = valor(terminos, t)
  % f(t): cada término racional, invertido por fracciones parciales, retardado y multiplicado por u(t - T).
  f = 0;
  for j = 1:size(terminos, 1)
    retardo = terminos{j, 3};
    if t >= retardo
      [r, p, e] = fracciones(terminos{j, 1}, terminos{j, 2});
      f = f + inversa(r, p, e, t - retardo);
    end
  end
end

function texto = numeros(valores)
  % Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero.
  cero = 1e-9 * max(abs(valores(:)));   % menor que esto, relativo al mayor, es redondeo
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    re = real(valores(k));
    im = imag(valores(k));
    if abs(re) <= cero, re = 0; end
    if abs(im) <= cero, im = 0; end
    partes{k} = sprintf('%.6g', re + 0);
    if im ~= 0, partes{k} = [partes{k} sprintf('%+.6gj', im)]; end
  end
  texto = strjoin(partes, ', ');
end
