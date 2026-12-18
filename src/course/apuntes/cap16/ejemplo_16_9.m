function ejemplo_16_9()
  % Ejemplo 16.9 (Alexander y Sadiku, 3.ª ed., sección 16.4, p. 729): una función de transferencia y tres respuestas.
  % Escalera con Vo = 1: Va = s + 1, Vi = Va + (s + 2) = 2s + 3, H = 1/(2s + 3).
  % Respuesta del libro: h = 0.5e^(-1.5t); escalón: (1 - e^(-1.5t))/3; 8cos 2t: (24/25)(-e^(-1.5t) + cos 2t + (4/3) sen 2t).
  va = [1 1];                          % Vo = 1 V: la carga y el inductor llevan 1 A, Va = s + 1
  i_entrada = va + [0 1];              % (s + 1) por el resistor de a, más 1 A: s + 2
  vi = va + i_entrada;                 % Vi = Va + 1 ohm (s + 2) = 2s + 3
  num = 1; den = vi;                   % H = Vo/Vi
  printf('H(s) = %s\n', cociente_texto(num, den));
  printf('impulso: vo(1 s) = %.6g V\n', inversa(num, den, 1));
  printf('escalón: vo(1 s) = %.6g V\n', inversa(num, conv(den, [1 0]), 1));
  printf('coseno: vo(1 s) = %.6g V\n', inversa(conv(num, [8 0]), conv(den, [1 0 4]), 1));
end

function f = inversa(num, den, t)
  % Valor en t > 0 de la inversa de N(s)/D(s), por fracciones parciales (sin los impulsos de la parte entera).
  % residue da los residuos r y los polos p; un polo repetido aparece seguido, con r/(s - p)^m para
  % m = 1, 2, ..., que en el tiempo es r t^(m-1)/(m-1)! e^(pt).
  [r, p] = residue(num, den);
  f = 0;
  m = 1;
  for k = 1:numel(p)
    if k > 1 && abs(p(k) - p(k - 1)) < 1e-6 * max(1, abs(p(k)))
      m = m + 1;
    else
      m = 1;
    end
    f = f + r(k) * t^(m - 1) / factorial(m - 1) * exp(p(k) * t);
  end
  f = real(f);
end

function t = poli_texto(c)
  % Texto de un polinomio (coeficientes en potencias decrecientes de s): [2 12 1] da 2s^2 + 12s + 1.
  grado = numel(c) - 1;
  t = '';
  for k = 1:numel(c)
    x = round(c(k) * 1e9) / 1e9 + 0;
    if x == 0
      continue
    end
    p = grado - k + 1;
    modulo = sprintf('%g', abs(x));
    if p == 0
      cuerpo = modulo;
    else
      if strcmp(modulo, '1')
        modulo = '';
      end
      if p == 1
        cuerpo = [modulo, 's'];
      else
        cuerpo = sprintf('%ss^%d', modulo, p);
      end
    end
    if isempty(t)
      if x < 0
        t = ['-', cuerpo];
      else
        t = cuerpo;
      end
    elseif x < 0
      t = [t, ' - ', cuerpo];
    else
      t = [t, ' + ', cuerpo];
    end
  end
  if isempty(t)
    t = '0';
  end
end

function t = cociente_texto(num, den)
  % N/D, con paréntesis en los polinomios de más de un término.
  partes = {poli_texto(num), poli_texto(den)};
  for k = 1:2
    if any(partes{k} == ' ')
      partes{k} = ['(', partes{k}, ')'];
    end
  end
  t = [partes{1}, '/', partes{2}];
end
