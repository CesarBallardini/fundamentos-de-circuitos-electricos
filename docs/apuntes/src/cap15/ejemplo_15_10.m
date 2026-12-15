function ejemplo_15_10()
  % Ejemplo 15.10 (Alexander y Sadiku, 3.ª ed., sección 15.4, pp. 694–695): un polo doble.
  % Residuos con residue (C, del término de potencia 2); v(1) con ellos.
  % Respuesta del libro: A = 1, B = −14, C = 22, D = 13 y v(t) = (1 + 14e^(−t) + 13e^(−2t) + 22te^(−2t))u(t)
  % (errata: −14e^(−t)).
  % v(t): un término (numerador, denominador, retardo) por fila.
  f_ = {[10 0 4], conv([1 0], conv([1 1], conv([1 2], [1 2]))), 0};
  [r, p, e] = fracciones(f_{1, 1}, f_{1, 2});
  printf('v(t) = %s\n', '1 − 14e^(−t) + 13e^(−2t) + 22t·e^(−2t)');
  printf('v(1) = %s\n', numeros(valor(f_, 1.0)));
  printf('A = %s\n', numeros(coeficiente(r, p, e, 0, 1)));
  printf('B = %s\n', numeros(coeficiente(r, p, e, -1, 1)));
  printf('C = %s\n', numeros(coeficiente(r, p, e, -2, 2)));
  printf('D = %s\n', numeros(coeficiente(r, p, e, -2, 1)));
  incisos = {'', f_};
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

function c = coeficiente(r, p, e, polo, potencia)
  % El residuo del término r/(s - polo)^potencia (parte real: los polos de estos ejemplos son reales).
  c = real(r(abs(p - polo) < 1e-6 & e == potencia));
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
