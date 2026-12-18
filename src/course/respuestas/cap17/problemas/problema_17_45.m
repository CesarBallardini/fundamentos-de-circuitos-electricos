function problema_17_45()
  % Problema 17.45 (Alexander y Sadiku, 3.ª ed., sección 17.5): RLC serie con tres armónicas: corrientes, Ief y P.
  % In = Vn/(R + j(w L - 1/(w C))); Ief = sqrt(sum(|In|^2)/2); P = R Ief^2.
  R = 10; L = 2e-3; C = 40e-6;
  V = [100 50 25];        % amplitudes [V]
  w = [1000 2000 3000];   % rad/s
  corrientes = V ./ (R + 1j * w * L + 1 ./ (1j * w * C));
  ief = sqrt(sum(abs(corrientes).^2) / 2);
  printf('I1, I2, I3 = %s A\n', texto(corrientes));
  printf('Ief = %s A\n', texto(ief));
  printf('P = %s W\n', texto(R * ief^2));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
