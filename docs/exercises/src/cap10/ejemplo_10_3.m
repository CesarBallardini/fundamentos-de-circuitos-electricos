function varargout = ejemplo_10_3()
  % Ejemplo 10.3 (Alexander y Sadiku, 3.a ed., seccion 10.3): analisis de lazo en ca (figura 10.7).
  % Planteo: Z I = V con I = [I1; I2; I3]; la fuente de 5 A fija I3 = 5. Io = -I2.
  % Respuesta del libro: Io = 6.12 /144.78 grados A.
  E = 20j;
  Z = [8 + 8j, 2j,     -10j;    % lazo 1
       2j,     4 - 4j,  2j;     % lazo 2
       0,      0,       1];     % lazo 3: I3 = 5
  V = [0; -E; 5];
  I = Z \ V;
  I1 = I(1); I2 = I(2); I3 = I(3);
  vE = -2j*(I1 - I2); vA = vE - 2j*(I3 - I2); vB = vE + 10j*(I1 - I3);
  S = [8*abs(I1)^2, 10j*abs(I1 - I3)^2, -2j*abs(I1 - I2)^2, -2j*abs(I3 - I2)^2, 4*abs(I2)^2, ...
       E*conj(I2), (vB - vA)*conj(5)] / 2;
  r = struct('Z', Z, 'V', V, 'I', I, 'Io', -I2, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('Io = %.4f /%.2f grados A\n', abs(r.Io), angle(r.Io)*180/pi);
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = ejemplo_10_3();
%! assert(abs(r.Io), 6.12, 5e-3);
%! assert(angle(r.Io)*180/pi, 144.78, 0.01);
%! assert(abs(r.sumaS), 0, 1e-9);
