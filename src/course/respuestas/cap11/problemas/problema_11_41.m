function problema_11_41()
  % Problema 11.41 (Alexander y Sadiku, 3.ª ed., sección 11.5): factor de potencia de dos redes.
  % fp = cos(∠Z), adelantado si la reactancia es capacitiva (∠Z < 0).
  par = @(z) 1 / sum(1 ./ z);   % impedancias en paralelo: par([Z1 Z2 ...])
  Z = [4 + par([-2i, 5i - 2i]), par([1, -1i + par([2i, 4 + 1i])])];
  partes = 'ab';
  for k = 1:2
    if imag(Z(k)) < 0
      tipo = 'adelantado';
    else
      tipo = 'atrasado';
    end
    printf('%s) Z = %.6g%+.6gj Ω\n', partes(k), real(Z(k)), imag(Z(k)));
    printf('%s) fp = %.6g\n', partes(k), real(Z(k)) / abs(Z(k)));
    printf('%s) fp es = %s\n', partes(k), tipo);
  end
end
