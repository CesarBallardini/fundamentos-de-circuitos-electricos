function problema_14_23()
  % Problema 14.23 (Alexander y Sadiku, 3.ª ed., sección 14.4): H(ω) con un polo doble leída de un diagrama.
  % Cero en el origen con K = 1, polo en 1 rad/s y polo doble en 10 rad/s.
  k = 10 ^ (0 / 20);
  n0 = 1;
  simples = [1.0 -1; 10.0 -2];   % filas [z n]
  cuad = zeros(0, 3);   % filas [ωn ζ n]
  printf('H(ω) = %s\n', forma_estandar(k, n0, simples, cuad, 'j\omega'));
end

function t = numero(x)
  % Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8}).
  if abs(x) < 1e-12
    t = '0';
    return
  end
  t = sprintf('%.4g', x);
  k = strfind(t, 'e');
  if ~isempty(k)
    t = sprintf('%s\\times 10^{%d}', t(1:k - 1), str2double(t(k + 1:end)));
  end
end

function t = forma_estandar(k, n0, simples, cuad, var)
  % La forma estándar en KaTeX, como la página de respuestas.
  arriba = {};
  abajo = {};
  if n0 ~= 0
    texto = var;
    if abs(n0) ~= 1
      texto = ['(' var ')'];
    end
    [arriba, abajo] = poner(arriba, abajo, texto, n0);
  end
  for i = 1:size(simples, 1)
    texto = ['(1 + ' var '/' numero(simples(i, 1)) ')'];
    if simples(i, 1) == 1
      texto = ['(1 + ' var ')'];
    end
    [arriba, abajo] = poner(arriba, abajo, texto, simples(i, 2));
  end
  for i = 1:size(cuad, 1)
    lineal = numero(2 * cuad(i, 2) / cuad(i, 1));
    if strcmp(lineal, '1')
      lineal = '';
    end
    cuadrado = [var '/' numero(cuad(i, 1))];
    if strcmp(numero(cuad(i, 1)), '1')
      cuadrado = var;
    end
    texto = ['\left[1 + j' lineal '\omega + (' cuadrado ')^{2}\right]'];
    [arriba, abajo] = poner(arriba, abajo, texto, cuad(i, 3));
  end
  kt = numero(k);
  if abs(k - 1) < 1e-12 && (~isempty(arriba) || ~isempty(abajo))
    kt = '';
  end
  numerador = [kt strjoin(arriba, '')];
  if isempty(numerador)
    numerador = '1';
  end
  t = ['$' numerador '$'];
  if ~isempty(abajo)
    t = ['$\frac{' numerador '}{' strjoin(abajo, '') '}$'];
  end
end

function [arriba, abajo] = poner(arriba, abajo, texto, n)
  % Agrega un factor arriba (n > 0) o abajo (n < 0), con su exponente si |n| > 1.
  if abs(n) ~= 1
    texto = sprintf('%s^{%d}', texto, abs(n));
  end
  if n > 0
    arriba{end + 1} = texto;
  else
    abajo{end + 1} = texto;
  end
end
