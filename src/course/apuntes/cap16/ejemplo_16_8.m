function ejemplo_16_8()
  % Ejemplo 16.8 (Alexander y Sadiku, 3.ª ed., sección 16.4, p. 728): transferencia por el método de la escalera.
  % Método de la escalera con Vo = 1: I2 = 0.5, V = (4s + 1)/(4s), I1 = V/(s + 4), Io = I1 + I2, H = 1/Io.
  % Respuesta del libro: H(s) = 4s(s + 4)/(2s^2 + 12s + 1).
  i2 = 0.5;                            % Vo = 1 V sobre 2 ohm
  v_n = [4 1]; v_d = [4 0];            % V = I2 (2 + 1/(2s)) = (4s + 1)/(4s)
  i1_n = v_n; i1_d = conv(v_d, [1 4]); % I1 = V/(s + 4)
  io_n = [0 i1_n] + i2 * i1_d;         % Io = I1 + I2
  io_d = i1_d;
  num = io_d; den = io_n;              % H = Vo/Io = 1/Io
  printf('H(s) = %s Ω\n', cociente_texto(num, den));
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
